from __future__ import annotations

from datetime import timedelta

import pandas as pd
from sqlalchemy.orm import Session

from app.models import SalesRecord


SALES_COLUMNS = [
    "order_id",
    "order_date",
    "customer_id",
    "customer_name",
    "region",
    "product_name",
    "category",
    "quantity",
    "revenue",
    "cost",
    "profit",
    "is_anomaly",
]


def money(value: float | int) -> float:
    return round(float(value or 0), 2)


def records_to_dataframe(db: Session) -> pd.DataFrame:
    rows = db.query(SalesRecord).all()
    if not rows:
        return pd.DataFrame(columns=SALES_COLUMNS)

    df = pd.DataFrame(
        [
            {
                "order_id": row.order_id,
                "order_date": row.order_date,
                "customer_id": row.customer_id,
                "customer_name": row.customer_name,
                "region": row.region,
                "product_name": row.product_name,
                "category": row.category,
                "quantity": row.quantity,
                "revenue": row.revenue,
                "cost": row.cost,
                "profit": row.profit,
                "is_anomaly": row.is_anomaly,
            }
            for row in rows
        ]
    )
    df["order_date"] = pd.to_datetime(df["order_date"])
    return df


def _empty_summary() -> dict:
    return {
        "kpis": {
            "total_revenue": 0,
            "total_profit": 0,
            "profit_margin": 0,
            "total_orders": 0,
            "average_order_value": 0,
            "active_customers": 0,
            "monthly_growth": 0,
            "anomalies": 0,
        },
        "monthly_revenue": [],
        "category_performance": [],
        "region_performance": [],
        "top_customers": [],
    }


def build_analytics_summary(db: Session) -> dict:
    df = records_to_dataframe(db)
    if df.empty:
        return _empty_summary()

    total_revenue = float(df["revenue"].sum())
    total_profit = float(df["profit"].sum())
    total_orders = int(df["order_id"].nunique())
    active_customers = int(df["customer_id"].nunique())
    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0
    average_order_value = total_revenue / total_orders if total_orders else 0

    monthly = (
        df.assign(month=df["order_date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
        .sort_values("month")
    )

    monthly_growth = 0
    if len(monthly) >= 2:
        latest = float(monthly.iloc[-1]["revenue"])
        previous = float(monthly.iloc[-2]["revenue"])
        monthly_growth = ((latest - previous) / previous * 100) if previous else 0

    category = (
        df.groupby("category", as_index=False)
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
        .sort_values("revenue", ascending=False)
    )

    region = (
        df.groupby("region", as_index=False)
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), customers=("customer_id", "nunique"))
        .sort_values("revenue", ascending=False)
    )

    customers = (
        df.groupby(["customer_id", "customer_name"], as_index=False)
        .agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
        .sort_values("revenue", ascending=False)
        .head(8)
    )

    return {
        "kpis": {
            "total_revenue": money(total_revenue),
            "total_profit": money(total_profit),
            "profit_margin": money(profit_margin),
            "total_orders": total_orders,
            "average_order_value": money(average_order_value),
            "active_customers": active_customers,
            "monthly_growth": money(monthly_growth),
            "anomalies": int(df["is_anomaly"].sum()),
        },
        "monthly_revenue": [
            {
                "month": row["month"],
                "revenue": money(row["revenue"]),
                "profit": money(row["profit"]),
                "orders": int(row["orders"]),
            }
            for row in monthly.to_dict(orient="records")
        ],
        "category_performance": [
            {
                "category": row["category"],
                "revenue": money(row["revenue"]),
                "profit": money(row["profit"]),
                "orders": int(row["orders"]),
            }
            for row in category.to_dict(orient="records")
        ],
        "region_performance": [
            {
                "region": row["region"],
                "revenue": money(row["revenue"]),
                "profit": money(row["profit"]),
                "customers": int(row["customers"]),
            }
            for row in region.to_dict(orient="records")
        ],
        "top_customers": [
            {
                "customer_id": row["customer_id"],
                "customer_name": row["customer_name"],
                "revenue": money(row["revenue"]),
                "profit": money(row["profit"]),
                "orders": int(row["orders"]),
            }
            for row in customers.to_dict(orient="records")
        ],
    }


def build_churn_risk(db: Session) -> list[dict]:
    df = records_to_dataframe(db)
    if df.empty:
        return []

    reference_date = df["order_date"].max() + timedelta(days=1)
    customers = (
        df.groupby(["customer_id", "customer_name"], as_index=False)
        .agg(
            last_order=("order_date", "max"),
            orders=("order_id", "nunique"),
            revenue=("revenue", "sum"),
            average_order=("revenue", "mean"),
        )
        .sort_values("last_order")
    )

    rows = []
    for row in customers.to_dict(orient="records"):
        recency_days = int((reference_date - row["last_order"]).days)
        risk_score = min(100, max(0, recency_days * 0.55 + max(0, 4 - int(row["orders"])) * 9))
        rows.append(
            {
                "customer_id": row["customer_id"],
                "customer_name": row["customer_name"],
                "last_order": row["last_order"].date().isoformat(),
                "orders": int(row["orders"]),
                "revenue": money(row["revenue"]),
                "risk_score": money(risk_score),
                "risk_band": "High" if risk_score >= 65 else "Medium" if risk_score >= 35 else "Low",
            }
        )

    return sorted(rows, key=lambda item: item["risk_score"], reverse=True)[:10]


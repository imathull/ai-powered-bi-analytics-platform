from __future__ import annotations

import re
from datetime import date

import numpy as np
import pandas as pd


COLUMN_ALIASES = {
    "orderid": "order_id",
    "order_id": "order_id",
    "order date": "order_date",
    "order_date": "order_date",
    "date": "order_date",
    "customerid": "customer_id",
    "customer_id": "customer_id",
    "customer name": "customer_name",
    "customer_name": "customer_name",
    "segment": "segment",
    "region": "region",
    "state": "region",
    "country": "country",
    "productid": "product_id",
    "product_id": "product_id",
    "product name": "product_name",
    "product_name": "product_name",
    "category": "category",
    "quantity": "quantity",
    "qty": "quantity",
    "unit price": "unit_price",
    "unit_price": "unit_price",
    "price": "unit_price",
    "discount": "discount",
    "revenue": "revenue",
    "sales": "revenue",
    "cost": "cost",
    "profit": "profit",
}

REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "customer_id",
    "customer_name",
    "segment",
    "region",
    "country",
    "product_id",
    "product_name",
    "category",
    "quantity",
    "unit_price",
    "discount",
    "revenue",
    "cost",
]

TEXT_COLUMNS = [
    "order_id",
    "customer_id",
    "customer_name",
    "segment",
    "region",
    "country",
    "product_id",
    "product_name",
    "category",
]

NUMERIC_COLUMNS = ["quantity", "unit_price", "discount", "revenue", "cost"]


def _normalize_column_name(name: str) -> str:
    compact = re.sub(r"[^a-z0-9]+", " ", str(name).strip().lower()).strip()
    compact_no_space = compact.replace(" ", "")
    return COLUMN_ALIASES.get(compact, COLUMN_ALIASES.get(compact_no_space, compact.replace(" ", "_")))


def _ensure_required_columns(df: pd.DataFrame) -> pd.DataFrame:
    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            df[column] = np.nan
    return df[REQUIRED_COLUMNS]


def clean_sales_dataframe(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    if raw_df.empty:
        raise ValueError("The uploaded dataset does not contain any rows")

    df = raw_df.copy()
    original_rows = len(df)
    df.columns = [_normalize_column_name(column) for column in df.columns]
    df = _ensure_required_columns(df)

    nulls_filled = int(df.isna().sum().sum())

    duplicate_subset = ["order_id"] if df["order_id"].notna().any() else None
    duplicates_removed = int(df.duplicated(subset=duplicate_subset).sum())
    df = df.drop_duplicates(subset=duplicate_subset).reset_index(drop=True)

    for column in TEXT_COLUMNS:
        df[column] = df[column].fillna("Unknown").astype(str).str.strip()
        df[column] = df[column].replace({"": "Unknown", "nan": "Unknown", "None": "Unknown"})

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    fallback_date = pd.Timestamp(date.today())
    df["order_date"] = df["order_date"].fillna(fallback_date)

    for column in NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="coerce").fillna(0)

    df["quantity"] = df["quantity"].clip(lower=0).round().astype(int)
    df["unit_price"] = df["unit_price"].clip(lower=0)
    df["discount"] = df["discount"].clip(lower=0, upper=0.95)

    computed_revenue = df["quantity"] * df["unit_price"] * (1 - df["discount"])
    df["revenue"] = np.where(df["revenue"] <= 0, computed_revenue, df["revenue"])

    estimated_cost = df["revenue"] * 0.65
    df["cost"] = np.where(df["cost"] <= 0, estimated_cost, df["cost"])
    df["profit"] = df["revenue"] - df["cost"]

    revenue_std = float(df["revenue"].std(ddof=0) or 0)
    if revenue_std > 0:
        z_scores = (df["revenue"] - df["revenue"].mean()) / revenue_std
        df["is_anomaly"] = z_scores.abs() > 2.8
    else:
        df["is_anomaly"] = False

    summary = {
        "original_rows": int(original_rows),
        "cleaned_rows": int(len(df)),
        "duplicates_removed": duplicates_removed,
        "nulls_filled": nulls_filled,
        "anomalies_detected": int(df["is_anomaly"].sum()),
    }

    return df, summary


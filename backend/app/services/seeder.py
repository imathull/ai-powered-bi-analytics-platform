from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models import Dataset, SalesRecord, User
from app.services.cleaning import clean_sales_dataframe


def seed_demo_data(db: Session) -> None:
    user = db.query(User).filter(User.email == "admin@example.com").first()
    if not user:
        user = User(
            email="admin@example.com",
            full_name="Demo Admin",
            role="admin",
            hashed_password=get_password_hash("admin123"),
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    if db.query(SalesRecord).first():
        return

    sample_path = Path(__file__).resolve().parents[3] / "data" / "sample_sales.csv"
    if not sample_path.exists():
        return

    raw_df = pd.read_csv(sample_path)
    cleaned_df, summary = clean_sales_dataframe(raw_df)
    dataset = Dataset(
        filename="sample_sales.csv",
        original_rows=summary["original_rows"],
        cleaned_rows=summary["cleaned_rows"],
        duplicates_removed=summary["duplicates_removed"],
        nulls_filled=summary["nulls_filled"],
        anomalies_detected=summary["anomalies_detected"],
        uploaded_by_id=user.id,
    )
    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    records = []
    for row in cleaned_df.to_dict(orient="records"):
        order_date = row["order_date"].date() if hasattr(row["order_date"], "date") else row["order_date"]
        records.append(
            SalesRecord(
                dataset_id=dataset.id,
                order_id=str(row["order_id"]),
                order_date=order_date,
                customer_id=str(row["customer_id"]),
                customer_name=str(row["customer_name"]),
                segment=str(row["segment"]),
                region=str(row["region"]),
                country=str(row["country"]),
                product_id=str(row["product_id"]),
                product_name=str(row["product_name"]),
                category=str(row["category"]),
                quantity=int(row["quantity"]),
                unit_price=float(row["unit_price"]),
                discount=float(row["discount"]),
                revenue=float(row["revenue"]),
                cost=float(row["cost"]),
                profit=float(row["profit"]),
                is_anomaly=bool(row["is_anomaly"]),
            )
        )

    db.bulk_save_objects(records)
    db.commit()


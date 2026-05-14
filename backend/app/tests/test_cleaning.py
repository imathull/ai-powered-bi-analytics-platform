from pathlib import Path

import pandas as pd

from app.services.cleaning import clean_sales_dataframe


def test_clean_sales_dataframe_removes_duplicates_and_computes_profit():
    raw = pd.DataFrame(
        [
            {
                "Order ID": "A-1",
                "Order Date": "2026-01-01",
                "Customer ID": "C-1",
                "Customer Name": "Acme",
                "Region": "Kerala",
                "Product ID": "P-1",
                "Product Name": "License",
                "Category": "Software",
                "Quantity": 2,
                "Unit Price": 100,
                "Discount": 0.1,
                "Revenue": None,
                "Cost": 80,
            },
            {
                "Order ID": "A-1",
                "Order Date": "2026-01-01",
                "Customer ID": "C-1",
                "Customer Name": "Acme",
                "Region": "Kerala",
                "Product ID": "P-1",
                "Product Name": "License",
                "Category": "Software",
                "Quantity": 2,
                "Unit Price": 100,
                "Discount": 0.1,
                "Revenue": None,
                "Cost": 80,
            },
        ]
    )

    cleaned, summary = clean_sales_dataframe(raw)

    assert summary["original_rows"] == 2
    assert summary["cleaned_rows"] == 1
    assert summary["duplicates_removed"] == 1
    assert cleaned.iloc[0]["revenue"] == 180
    assert cleaned.iloc[0]["profit"] == 100


def test_upload_test_sales_csv_exercises_cleaning_rules():
    sample_path = Path(__file__).resolve().parents[3] / "data" / "upload_test_sales.csv"
    raw = pd.read_csv(sample_path)

    cleaned, summary = clean_sales_dataframe(raw)

    assert summary["original_rows"] == 12
    assert summary["cleaned_rows"] == 11
    assert summary["duplicates_removed"] == 1
    assert summary["nulls_filled"] > 0
    assert cleaned["order_id"].is_unique
    assert cleaned["order_date"].isna().sum() == 0
    assert cleaned.loc[cleaned["order_id"] == "TEST-9001", "revenue"].iloc[0] == 57000
    assert cleaned.loc[cleaned["order_id"] == "TEST-9010", "customer_name"].iloc[0] == "Unknown"

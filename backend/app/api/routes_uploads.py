from io import BytesIO

import pandas as pd
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db, require_roles
from app.models import Dataset, SalesRecord, User
from app.services.cleaning import clean_sales_dataframe


router = APIRouter(prefix="/uploads", tags=["uploads"])


def _read_upload(file: UploadFile, content: bytes) -> pd.DataFrame:
    filename = file.filename or ""
    suffix = filename.rsplit(".", 1)[-1].lower()
    if suffix == "csv":
        return pd.read_csv(BytesIO(content))
    if suffix in {"xlsx", "xls"}:
        return pd.read_excel(BytesIO(content))
    raise HTTPException(status_code=400, detail="Only CSV and Excel files are supported")


@router.post("", status_code=status.HTTP_201_CREATED)
async def upload_sales_file(
    file: UploadFile = File(...),
    current_user: User = Depends(require_roles("admin", "analyst")),
    db: Session = Depends(get_db),
) -> dict:
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    raw_df = _read_upload(file, content)
    try:
        cleaned_df, summary = clean_sales_dataframe(raw_df)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    dataset = Dataset(
        filename=file.filename or "upload",
        original_rows=summary["original_rows"],
        cleaned_rows=summary["cleaned_rows"],
        duplicates_removed=summary["duplicates_removed"],
        nulls_filled=summary["nulls_filled"],
        anomalies_detected=summary["anomalies_detected"],
        uploaded_by_id=current_user.id,
    )
    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    records = []
    for row in cleaned_df.to_dict(orient="records"):
        order_date = row["order_date"]
        if hasattr(order_date, "date"):
            order_date = order_date.date()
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

    return {
        "dataset_id": dataset.id,
        "filename": dataset.filename,
        "summary": summary,
        "message": "File cleaned, validated, and stored successfully",
    }


@router.get("")
def list_uploads(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[dict]:
    uploads = db.query(Dataset).order_by(Dataset.created_at.desc()).limit(20).all()
    return [
        {
            "id": upload.id,
            "filename": upload.filename,
            "original_rows": upload.original_rows,
            "cleaned_rows": upload.cleaned_rows,
            "duplicates_removed": upload.duplicates_removed,
            "nulls_filled": upload.nulls_filled,
            "anomalies_detected": upload.anomalies_detected,
            "created_at": upload.created_at.isoformat(),
        }
        for upload in uploads
    ]

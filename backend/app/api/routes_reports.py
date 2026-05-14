from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models import User
from app.services.reports import generate_excel_export, generate_pdf_report


router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/pdf")
def executive_pdf(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> FileResponse:
    report_path = generate_pdf_report(db)
    return FileResponse(report_path, filename=report_path.name, media_type="application/pdf")


@router.get("/excel")
def excel_export(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> FileResponse:
    export_path = generate_excel_export(db)
    return FileResponse(
        export_path,
        filename=export_path.name,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


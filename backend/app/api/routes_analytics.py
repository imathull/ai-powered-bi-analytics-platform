from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models import User
from app.services.analytics import build_analytics_summary, build_churn_risk
from app.services.forecasting import forecast_sales
from app.services.insights import generate_insights


router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary")
def analytics_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    return build_analytics_summary(db)


@router.get("/forecast")
def sales_forecast(
    periods: int = 6,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    return forecast_sales(db, periods=periods)


@router.get("/insights")
def smart_insights(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    return {"insights": generate_insights(db)}


@router.get("/churn-risk")
def churn_risk(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    return {"customers": build_churn_risk(db)}


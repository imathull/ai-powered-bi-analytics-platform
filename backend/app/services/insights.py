from __future__ import annotations

from sqlalchemy.orm import Session

from app.services.analytics import build_analytics_summary, build_churn_risk
from app.services.forecasting import forecast_sales


def generate_insights(db: Session) -> list[dict]:
    summary = build_analytics_summary(db)
    forecast = forecast_sales(db, periods=3)
    churn = build_churn_risk(db)
    kpis = summary["kpis"]
    insights: list[dict] = []

    growth = kpis["monthly_growth"]
    if growth > 10:
        insights.append(
            {
                "title": "Revenue momentum is accelerating",
                "body": f"Latest monthly revenue increased by {growth}% compared with the previous month.",
                "severity": "positive",
                "metric": "Monthly growth",
                "recommendation": "Protect stock and campaign budgets for the regions driving this growth.",
            }
        )
    elif growth < -10:
        insights.append(
            {
                "title": "Revenue dropped sharply",
                "body": f"Latest monthly revenue declined by {abs(growth)}% compared with the previous month.",
                "severity": "warning",
                "metric": "Monthly growth",
                "recommendation": "Review discounting, inventory availability, and category demand changes.",
            }
        )

    if summary["region_performance"]:
        top_region = summary["region_performance"][0]
        insights.append(
            {
                "title": f"{top_region['region']} is the strongest region",
                "body": f"{top_region['region']} generated revenue of {top_region['revenue']}.",
                "severity": "positive",
                "metric": "Regional revenue",
                "recommendation": "Use the same sales playbook in similar regions.",
            }
        )

    if summary["category_performance"]:
        top_category = summary["category_performance"][0]
        weakest_category = summary["category_performance"][-1]
        insights.append(
            {
                "title": f"{top_category['category']} leads product revenue",
                "body": f"{top_category['category']} outperformed other categories with revenue of {top_category['revenue']}.",
                "severity": "positive",
                "metric": "Category revenue",
                "recommendation": f"Compare pricing and promotions against {weakest_category['category']} to find margin gaps.",
            }
        )

    if forecast["forecast"]:
        first = forecast["forecast"][0]["predicted_revenue"]
        last = forecast["forecast"][-1]["predicted_revenue"]
        direction = "increase" if last >= first else "decrease"
        insights.append(
            {
                "title": "Forecast indicates next-quarter direction",
                "body": f"The model expects revenue to {direction} from {first} to {last} over the next three months.",
                "severity": "neutral",
                "metric": "Forecast",
                "recommendation": "Treat this as a directional signal and retrain after each new upload.",
            }
        )

    high_risk = [customer for customer in churn if customer["risk_band"] == "High"]
    if high_risk:
        insights.append(
            {
                "title": "High churn risk customers detected",
                "body": f"{len(high_risk)} customers show high inactivity-based churn risk.",
                "severity": "warning",
                "metric": "Churn risk",
                "recommendation": "Prioritize retention outreach for the highest revenue accounts first.",
            }
        )

    if kpis["anomalies"] > 0:
        insights.append(
            {
                "title": "Anomalous transactions found",
                "body": f"{kpis['anomalies']} sales rows are statistically unusual compared with the rest of the dataset.",
                "severity": "warning",
                "metric": "Anomaly detection",
                "recommendation": "Audit these records before using them for executive reporting.",
            }
        )

    return insights[:8]


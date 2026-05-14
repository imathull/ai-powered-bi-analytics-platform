from __future__ import annotations

from datetime import datetime
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from sqlalchemy.orm import Session

from app.services.analytics import build_analytics_summary, records_to_dataframe
from app.services.forecasting import forecast_sales
from app.services.insights import generate_insights


REPORT_DIR = Path(__file__).resolve().parents[2] / "reports"


def _report_path(prefix: str, suffix: str) -> Path:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    return REPORT_DIR / f"{prefix}_{timestamp}.{suffix}"


def generate_pdf_report(db: Session) -> Path:
    summary = build_analytics_summary(db)
    forecast = forecast_sales(db, periods=3)
    insights = generate_insights(db)
    path = _report_path("executive_report", "pdf")

    doc = SimpleDocTemplate(str(path), pagesize=A4)
    styles = getSampleStyleSheet()
    story = [
        Paragraph("AI Powered BI Executive Report", styles["Title"]),
        Spacer(1, 16),
        Paragraph("KPI Summary", styles["Heading2"]),
    ]

    kpis = summary["kpis"]
    kpi_table = Table(
        [
            ["Metric", "Value"],
            ["Total Revenue", kpis["total_revenue"]],
            ["Total Profit", kpis["total_profit"]],
            ["Profit Margin", f"{kpis['profit_margin']}%"],
            ["Monthly Growth", f"{kpis['monthly_growth']}%"],
            ["Total Orders", kpis["total_orders"]],
        ]
    )
    kpi_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#111827")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d1d5db")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("PADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.extend([kpi_table, Spacer(1, 16), Paragraph("Smart Insights", styles["Heading2"])])

    for insight in insights:
        story.append(Paragraph(f"<b>{insight['title']}</b>: {insight['body']}", styles["BodyText"]))
        story.append(Spacer(1, 8))

    story.extend([Spacer(1, 8), Paragraph("Forecast", styles["Heading2"])])
    forecast_table = Table(
        [["Month", "Predicted Revenue"]]
        + [[row["month"], row["predicted_revenue"]] for row in forecast["forecast"]]
    )
    forecast_table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d1d5db"))]))
    story.append(forecast_table)
    doc.build(story)
    return path


def generate_excel_export(db: Session) -> Path:
    path = _report_path("analytics_export", "xlsx")
    summary = build_analytics_summary(db)
    forecast = forecast_sales(db, periods=6)
    sales_df = records_to_dataframe(db)

    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        pd.DataFrame([summary["kpis"]]).to_excel(writer, sheet_name="KPIs", index=False)
        pd.DataFrame(summary["monthly_revenue"]).to_excel(writer, sheet_name="Monthly Trend", index=False)
        pd.DataFrame(summary["category_performance"]).to_excel(
            writer, sheet_name="Categories", index=False
        )
        pd.DataFrame(summary["region_performance"]).to_excel(writer, sheet_name="Regions", index=False)
        pd.DataFrame(forecast["forecast"]).to_excel(writer, sheet_name="Forecast", index=False)
        sales_df.to_excel(writer, sheet_name="Cleaned Sales", index=False)

    return path

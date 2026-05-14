from __future__ import annotations

import numpy as np
from sklearn.linear_model import LinearRegression
from sqlalchemy.orm import Session

from app.services.analytics import money, records_to_dataframe


def forecast_sales(db: Session, periods: int = 6) -> dict:
    periods = max(1, min(periods, 12))
    df = records_to_dataframe(db)
    if df.empty:
        return {"history": [], "forecast": [], "model": "linear_regression", "confidence": "low"}

    monthly = df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum().sort_index()
    history = [{"month": str(month), "revenue": money(value)} for month, value in monthly.items()]

    if len(monthly) < 2:
        last_month = monthly.index[-1]
        baseline = float(monthly.iloc[-1])
        forecast = [
            {"month": str(last_month + step), "predicted_revenue": money(baseline)}
            for step in range(1, periods + 1)
        ]
        return {
            "history": history,
            "forecast": forecast,
            "model": "linear_regression",
            "confidence": "low",
        }

    x = np.arange(len(monthly)).reshape(-1, 1)
    y = monthly.to_numpy(dtype=float)
    model = LinearRegression()
    model.fit(x, y)

    forecast_rows = []
    for step in range(1, periods + 1):
        month = monthly.index[-1] + step
        index_value = len(monthly) + step - 1
        prediction = max(float(model.predict(np.array([[index_value]]))[0]), 0)
        forecast_rows.append({"month": str(month), "predicted_revenue": money(prediction)})

    slope = float(model.coef_[0])
    confidence = "medium" if len(monthly) >= 6 else "low"

    return {
        "history": history,
        "forecast": forecast_rows,
        "model": "linear_regression",
        "slope": money(slope),
        "confidence": confidence,
    }


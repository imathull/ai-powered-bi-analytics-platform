from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.models import User
from app.services.integrations import fetch_currency_rates, fetch_weather_snapshot


router = APIRouter(prefix="/integrations", tags=["integrations"])


@router.get("/currency")
async def currency_rates(
    base: str = "USD",
    current_user: User = Depends(get_current_user),
) -> dict:
    return await fetch_currency_rates(base=base)


@router.get("/weather")
async def weather_snapshot(
    latitude: float = 10.8505,
    longitude: float = 76.2711,
    current_user: User = Depends(get_current_user),
) -> dict:
    return await fetch_weather_snapshot(latitude=latitude, longitude=longitude)


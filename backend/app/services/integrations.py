from __future__ import annotations

import httpx


async def fetch_currency_rates(base: str = "USD") -> dict:
    base = base.upper().strip()[:3] or "USD"
    url = f"https://open.er-api.com/v6/latest/{base}"
    try:
        async with httpx.AsyncClient(timeout=8) as client:
            response = await client.get(url)
            response.raise_for_status()
            payload = response.json()
        rates = payload.get("rates", {})
        return {
            "base": base,
            "rates": {
                "INR": rates.get("INR"),
                "EUR": rates.get("EUR"),
                "GBP": rates.get("GBP"),
                "AED": rates.get("AED"),
            },
            "source": "open.er-api.com",
        }
    except Exception:
        return {
            "base": base,
            "rates": {"INR": 83.2, "EUR": 0.92, "GBP": 0.79, "AED": 3.67},
            "source": "fallback",
        }


async def fetch_weather_snapshot(latitude: float, longitude: float) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation",
    }
    try:
        async with httpx.AsyncClient(timeout=8) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            payload = response.json()
        current = payload.get("current", {})
        return {
            "latitude": latitude,
            "longitude": longitude,
            "temperature": current.get("temperature_2m"),
            "humidity": current.get("relative_humidity_2m"),
            "precipitation": current.get("precipitation"),
            "source": "open-meteo.com",
        }
    except Exception:
        return {
            "latitude": latitude,
            "longitude": longitude,
            "temperature": None,
            "humidity": None,
            "precipitation": None,
            "source": "unavailable",
        }


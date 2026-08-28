from fastapi import APIRouter, Query
from app.services.weather_service import get_weather_data, get_irrigation_advisory

router = APIRouter()

@router.get("/current")
async def current_weather(city: str = Query("New Delhi")):
    data = await get_weather_data(city=city)
    advisory = get_irrigation_advisory(data["temp"], data["humidity"], data["rain_forecast"])
    return {"weather": data, "advisory": advisory}

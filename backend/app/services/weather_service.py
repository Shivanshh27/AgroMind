import httpx
from app.config import settings

async def get_weather_data(city: str = "New Delhi") -> dict:
    if settings.OPENWEATHER_API_KEY:
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={settings.OPENWEATHER_API_KEY}"
            async with httpx.AsyncClient() as client:
                resp = await client.get(url, timeout=5.0)
                if resp.status_code == 200:
                    data = resp.json()
                    return {
                        "city": data.get("name", city),
                        "temp": data["main"]["temp"],
                        "humidity": data["main"]["humidity"],
                        "description": data["weather"][0]["description"].capitalize(),
                        "wind_speed": data["wind"]["speed"],
                        "rain_forecast": data.get("rain", {}).get("1h", 0.0)
                    }
        except Exception as e:
            print(f"Weather API error: {e}")

    # Default mock fallback
    return {
        "city": city,
        "temp": 26.5,
        "humidity": 68.0,
        "description": "Partly Cloudy",
        "wind_speed": 4.2,
        "rain_forecast": 2.5
    }

def get_irrigation_advisory(temp: float, humidity: float, rain_forecast: float) -> dict:
    if rain_forecast >= 10.0:
        return {
            "status": "SKIP",
            "urgency": "LOW",
            "message": f"Expected rainfall ({rain_forecast}mm) is sufficient. Avoid over-watering."
        }
    elif temp > 32.0 and humidity < 35.0:
        return {
            "status": "IRRIGATE_NOW",
            "urgency": "HIGH",
            "message": "High temperature detected. Apply 20-25mm irrigation to protect crop against heat stress."
        }
    else:
        return {
            "status": "SCHEDULED",
            "urgency": "MEDIUM",
            "message": "Normal soil moisture levels. Maintain standard watering cycle."
        }

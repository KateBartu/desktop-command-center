import requests


FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
EUGENE_LATITUDE = 44.0521
EUGENE_LONGITUDE = -123.0868


def describe_weather_code(weather_code):
    """Return a simple description for an Open-Meteo weather code."""
    if weather_code == 0:
        return "Clear"
    if weather_code in (1, 2):
        return "Partly cloudy"
    if weather_code == 3:
        return "Cloudy"
    if weather_code in (45, 48):
        return "Foggy"
    if weather_code in (51, 53, 55, 56, 57):
        return "Drizzle"
    if weather_code in (61, 63, 65, 66, 67, 80, 81, 82):
        return "Rain"
    if weather_code in (71, 73, 75, 77, 85, 86):
        return "Snow"
    if weather_code in (95, 96, 99):
        return "Thunderstorm"

    return "Unknown"


def get_weather():
    """Fetch current weather for Eugene, Oregon from Open-Meteo."""
    params = {
        "latitude": EUGENE_LATITUDE,
        "longitude": EUGENE_LONGITUDE,
        "current": (
            "temperature_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
    }

    try:
        response = requests.get(FORECAST_URL, params=params, timeout=10)
        response.raise_for_status()
        weather_data = response.json()
        current_weather = weather_data.get("current", {})
        weather_code = current_weather.get("weather_code")

        return {
            "temperature": current_weather.get("temperature_2m"),
            "feels_like": current_weather.get("apparent_temperature"),
            "precipitation": current_weather.get("precipitation"),
            "wind_speed": current_weather.get("wind_speed_10m"),
            "weather_description": describe_weather_code(weather_code),
            "error": None,
        }
    except requests.RequestException:
        return {
            "temperature": None,
            "feels_like": None,
            "precipitation": None,
            "wind_speed": None,
            "weather_description": "Unknown",
            "error": "Weather is unavailable right now.",
        }

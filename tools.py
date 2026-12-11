import json
import requests


def calculate(operation: str, a: float, b: float) -> str:
    """Perform basic math between two numbers and return the result as text."""
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return json.dumps({"error": "Cannot divide by zero"})
        result = a / b
    else:
        return json.dumps({"error": f"Unknown operation: {operation}"})

    return json.dumps({"result": result})


def get_weather(city: str) -> str:
    
    """Get current weather information for a city using Open-Meteo.

    Args:
        city: Name of the city, for example 'Chennai' or 'Tokyo'.
    """
    geo_res = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
        timeout=10,
    ).json()

    results = geo_res.get("results")
    if not results:
        return json.dumps({"error": f"Could not find location for '{city}'"})

    lat = results[0]["latitude"]
    lon = results[0]["longitude"]
    resolved_name = results[0]["name"]

    weather_res = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": lat, "longitude": lon, "current_weather": True},
        timeout=10,
    ).json()

    current = weather_res.get("current_weather", {})
    return json.dumps({
        "city": resolved_name,
        "temperature_c": current.get("temperature"),
        "windspeed_kmh": current.get("windspeed"),
    })



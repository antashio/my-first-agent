import json
import requests
from google import genai
from google.genai import types


def calculate(operation: str, a: float, b: float) -> str:
    """Perform basic math between two numbers.

    Args:
        operation: One of 'add', 'subtract', 'multiply', or 'divide'.
        a: First number.
        b: Second number.
    """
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
        return json.dumps({"error": f"Unsupported operation: {operation}"})

    return json.dumps({"operation": operation, "a": a, "b": b, "result": result})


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


client = genai.Client()

# Disabling automatic execution for a moment so we can SEE Gemini's raw tool request!
config = types.GenerateContentConfig(
    tools=[calculate, get_weather],
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
)

prompt = "What is 148 * 37, and what's the current weather in Tokyo?"
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=config,
)

print("Text response:", response.text)
print("Function calls requested by Gemini:")
if response.function_calls:
    for call in response.function_calls:
        print(f"  - Tool: {call.name} | Args: {call.args}")
import requests

def get_weather(lat, lon):
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        "&current=temperature_2m,relative_humidity_2m,precipitation"
    )

    res = requests.get(url)
    raw = res.json()

    current = raw.get("current", {})

    return {
        "temp": current.get("temperature_2m", 0),
        "humidity": current.get("relative_humidity_2m", 0),
        "rain": current.get("precipitation", 0),
        "description": "live weather"
    }

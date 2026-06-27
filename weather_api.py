import requests
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()


API_KEY = os.getenv("WEATHER_API_KEY")


def get_weather(city):

    # -----------------------
    # Weather API
    # -----------------------

    weather_url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    weather = requests.get(weather_url).json()

    if weather.get("cod") != 200:
        return None

    lat = weather["coord"]["lat"]
    lon = weather["coord"]["lon"]

    # -----------------------
    # AQI API
    # -----------------------

    aqi_url = (
        f"https://api.openweathermap.org/data/2.5/air_pollution?"
        f"lat={lat}&lon={lon}&appid={API_KEY}"
    )

    aqi = requests.get(aqi_url).json()
    now = datetime.now()

    return {

    "city": city,

    "feels_like": weather["main"]["feels_like"],

    "humidity": weather["main"]["humidity"],

    "pressure": weather["main"]["pressure"],

    "wind_speed": weather["wind"]["speed"],

    "clouds": weather["clouds"]["all"],

    "visibility": weather["visibility"],

    "aqi": aqi["list"][0]["main"]["aqi"],

    "hour": now.hour,

    "month": now.month,

    "lat": lat,

    "lon": lon

    }
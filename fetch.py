import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('WEATHER_API_KEY')

cities = [
    "Mumbai","Delhi","Bengaluru","Hyderabad","Chennai",
    "Kolkata","Pune","Ahmedabad","Jaipur","Lucknow",
    "Nagpur","Indore","Surat","Bhopal","Patna",
    "Kanpur","Kochi","Mysore","Shimla","Goa"
]

records = []


def create_risk(feels_like, aqi):
    """
    Environmental Risk Label
    """

    # AQI: 1=Good ... 5=Very Poor

    if feels_like >= 42 or aqi >= 5:
        return "High"

    elif feels_like >= 34 or aqi >= 3:
        return "Medium"

    else:
        return "Low"


for city in cities:

    print(f"Fetching {city}")

    weather_url = (
        f"https://api.openweathermap.org/data/2.5/forecast?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    weather = requests.get(weather_url).json()

    if weather.get("cod") != "200":
        print("Failed")
        continue

    # ------------------------
    # AQI API
    # ------------------------

    lat = weather["city"]["coord"]["lat"]
    lon = weather["city"]["coord"]["lon"]

    aqi_url = (
        f"https://api.openweathermap.org/data/2.5/air_pollution?"
        f"lat={lat}&lon={lon}&appid={API_KEY}"
    )

    aqi_data = requests.get(aqi_url).json()

    aqi = aqi_data["list"][0]["main"]["aqi"]

    # ------------------------
    # Forecast Records
    # ------------------------

    for item in weather["list"]:

        dt = pd.to_datetime(item["dt_txt"])

        feels_like = item["main"]["feels_like"]

        records.append({

            "city": city,

            "feels_like": feels_like,

            "humidity": item["main"]["humidity"],

            "pressure": item["main"]["pressure"],

            "wind_speed": item["wind"]["speed"],

            "clouds": item["clouds"]["all"],

            "visibility": item.get("visibility",10000),

            "aqi": aqi,

            "hour": dt.hour,

            "month": dt.month,

            "risk": create_risk(
                feels_like,
                aqi
            )

        })

df = pd.DataFrame(records)

os.makedirs("data",exist_ok=True)

df.to_csv(
    "data/environment_dataset.csv",
    index=False
)

print(df.head())

print(df.shape)

print(df["risk"].value_counts())
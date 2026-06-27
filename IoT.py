import streamlit as st
import pandas as pd
import requests
import plotly.express as px

from weather_api import get_weather
from predictor import predict_risk
from risk_engine import generate_recommendations
import os
from dotenv  import load_dotenv

load_dotenv()
# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI IoT Environmental Risk Monitor",
    page_icon="🌍",
    layout="wide"
)

# =====================================================
# TITLE
# =====================================================

st.title("🌍 AI-Powered IoT Environmental Risk Monitoring System")

st.markdown(
"""
This dashboard analyzes **live weather** and **air quality**
to predict environmental risk using Machine Learning.
"""
)

# =====================================================
# SIDEBAR
# =====================================================

cities = [
    "Mumbai","Delhi","Bengaluru","Hyderabad","Chennai",
    "Kolkata","Pune","Ahmedabad","Jaipur","Lucknow",
    "Nagpur","Indore","Surat","Bhopal","Patna",
    "Kanpur","Kochi","Mysore","Shimla","Goa"
]

city = st.sidebar.selectbox(
    "Select City",
    cities
)

# =====================================================
# FETCH WEATHER
# =====================================================

weather = get_weather(city)
# st.write(weather)

if weather is None:

    st.error("Unable to fetch weather data.")

    st.stop()

# =====================================================
# ML PREDICTION
# =====================================================

prediction, confidence = predict_risk(weather)

recommendations = generate_recommendations(
    prediction,
    weather
)

# =====================================================
# CURRENT WEATHER
# =====================================================

st.header(f"📍 {city}")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "🌡 Feels Like",
    f"{weather['feels_like']} °C"
)

c2.metric(
    "💧 Humidity",
    f"{weather['humidity']} %"
)

c3.metric(
    "🌫 AQI",
    weather["aqi"]
)

c4.metric(
    "🌬 Wind",
    f"{weather['wind_speed']} m/s"
)

c5, c6, c7 = st.columns(3)

c5.metric(
    "☁ Clouds",
    f"{weather['clouds']} %"
)

c6.metric(
    "👁 Visibility",
    f"{weather['visibility']/1000:.1f} km"
)

c7.metric(
    "🧭 Pressure",
    f"{weather['pressure']} hPa"
)

st.divider()

# =====================================================
# RISK ALERT
# =====================================================

st.subheader("🚨 Environmental Risk")

if prediction == "Low":

    st.success(
        f"🟢 LOW RISK\n\nConfidence : {confidence}%"
    )

elif prediction == "Medium":

    st.warning(
        f"🟠 MEDIUM RISK\n\nConfidence : {confidence}%"
    )

else:

    st.error(
        f"🔴 HIGH RISK\n\nConfidence : {confidence}%"
    )

# =====================================================
# RECOMMENDATIONS
# =====================================================

st.subheader("💡 AI Recommendations")

for item in recommendations:

    st.write(item)

st.divider()

# =====================================================
# MAP
# =====================================================

st.subheader("📍 Location")

map_df = pd.DataFrame({

    "lat":[weather["lat"]],

    "lon":[weather["lon"]]

})

st.map(map_df)

# =====================================================
# FORECAST API
# =====================================================

API_KEY = os.getenv('WEATHER_API_KEY')

forecast_url = (
    f"https://api.openweathermap.org/data/2.5/forecast?"
    f"q={city}&appid={API_KEY}&units=metric"
)

forecast = requests.get(
    forecast_url
).json()

forecast_records = []
if "list" not in forecast:
    st.error(forecast)
    st.stop()

for item in forecast["list"]:

    forecast_records.append({

        "Time": item["dt_txt"],

        "Temperature": item["main"]["temp"],

        "Humidity": item["main"]["humidity"],

        "Feels Like": item["main"]["feels_like"]

    })

forecast_df = pd.DataFrame(
    forecast_records
)

# =====================================================
# CHARTS
# =====================================================

st.subheader("📈 Temperature Forecast")

fig = px.line(

    forecast_df,

    x="Time",

    y="Temperature",

    markers=True

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader("💧 Humidity Forecast")

fig2 = px.line(

    forecast_df,

    x="Time",

    y="Humidity",

    markers=True

)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.subheader("🌡 Feels Like Forecast")

fig3 = px.line(

    forecast_df,

    x="Time",

    y="Feels Like",

    markers=True

)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =====================================================
# FORECAST TABLE
# =====================================================

st.subheader("📋 Forecast Data")

st.dataframe(
    forecast_df,
    use_container_width=True
)

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "Built using Streamlit • OpenWeather API • Random Forest Classifier • Plotly"
)
"""
risk_engine.py

Generates environmental alerts and safety recommendations
based on predicted risk and live weather conditions.
"""


def generate_recommendations(risk, weather):
    """
    Parameters
    ----------
    risk : str
        Low / Medium / High

    weather : dict
        Dictionary containing weather information

    Returns
    -------
    recommendations : list
    """

    recommendations = []

    feels_like = weather["feels_like"]
    humidity = weather["humidity"]
    aqi = weather["aqi"]
    wind = weather["wind_speed"]

    # ----------------------------------
    # Risk Level Recommendations
    # ----------------------------------

    if risk == "Low":

        recommendations.append("✅ Environmental conditions are safe.")
        recommendations.append("🚶 Outdoor activities are safe.")
        recommendations.append("💧 Stay hydrated throughout the day.")

    elif risk == "Medium":

        recommendations.append("⚠ Moderate environmental risk detected.")
        recommendations.append("🥤 Drink plenty of water.")
        recommendations.append("🧢 Wear light-colored clothing.")
        recommendations.append("🌤 Avoid prolonged exposure during afternoon.")

    else:

        recommendations.append("🚨 HIGH ENVIRONMENTAL RISK!")
        recommendations.append("🏠 Stay indoors whenever possible.")
        recommendations.append("💧 Increase water intake.")
        recommendations.append("🚫 Avoid strenuous outdoor activities.")

    # ----------------------------------
    # AQI Recommendations
    # ----------------------------------

    if aqi >= 4:

        recommendations.append("😷 Poor air quality. Wear an N95 mask.")

    elif aqi == 3:

        recommendations.append("🌫 Air quality is moderate. Sensitive groups should limit outdoor exposure.")

    # ----------------------------------
    # Heat Recommendations
    # ----------------------------------

    if feels_like >= 40:

        recommendations.append("🔥 Extreme heat detected.")
        recommendations.append("🧴 Use sunscreen and stay in shaded areas.")

    elif feels_like >= 35:

        recommendations.append("🌡 High heat conditions. Take frequent breaks outdoors.")

    # ----------------------------------
    # Humidity
    # ----------------------------------

    if humidity >= 80:

        recommendations.append("💦 High humidity may increase heat stress.")

    elif humidity <= 25:

        recommendations.append("🌵 Very dry weather. Stay hydrated.")

    # ----------------------------------
    # Wind
    # ----------------------------------

    if wind >= 10:

        recommendations.append("💨 Strong winds detected. Secure loose outdoor objects.")

    return recommendations
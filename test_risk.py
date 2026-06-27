from risk_engine import generate_recommendations

weather = {

    "feels_like": 42,

    "humidity": 85,

    "aqi": 4,

    "wind_speed": 5

}

recommendations = generate_recommendations(
    "High",
    weather
)

print("\nRecommendations\n")

for r in recommendations:

    print(r)
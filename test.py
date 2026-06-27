from predictor import predict_risk

sample = {
    "city": "Mumbai",
    "feels_like": 39,
    "humidity": 84,
    "pressure": 1002,
    "wind_speed": 4.3,
    "clouds": 82,
    "visibility": 7000,
    "aqi": 3,
    "hour": 15,
    "month": 6
}

risk, confidence = predict_risk(sample)

print("Prediction :", risk)
print("Confidence :", confidence)
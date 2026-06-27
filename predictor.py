import joblib
import pandas as pd

model = joblib.load("models/environment_risk_model.pkl")

MODEL_FEATURES = [
    "city",
    "feels_like",
    "humidity",
    "pressure",
    "wind_speed",
    "clouds",
    "visibility",
    "aqi",
    "hour",
    "month"
]

def predict_risk(weather_data):

    df = pd.DataFrame([weather_data])

    # Keep only the columns the model was trained on
    df = df[MODEL_FEATURES]
    # print(df.columns.tolist())

    prediction = model.predict(df)[0]

    confidence = model.predict_proba(df).max() * 100

    return prediction, round(confidence, 2)
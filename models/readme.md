# 🌍 AI-Powered IoT Environmental Risk Monitoring System

An end-to-end AI/ML project that combines **live weather**, **air quality (AQI)**, and **machine learning** to assess environmental risk and provide personalized safety recommendations.

---

## 📌 Project Overview

This application fetches real-time weather and air pollution data using the OpenWeather API and predicts environmental risk using a trained Random Forest Classifier.

The dashboard provides:

- 🌡 Live Weather Data
- 🌫 Air Quality Index (AQI)
- 🤖 AI-based Environmental Risk Prediction
- 💡 Personalized Safety Recommendations
- 📈 Weather Forecast Charts
- 🗺 Interactive Location Map

---

## 🚀 Features

- Real-time Weather API Integration
- Real-time Air Pollution API Integration
- Machine Learning Classification
- Environmental Risk Prediction (Low / Medium / High)
- AI Recommendation Engine
- Interactive Streamlit Dashboard
- Plotly Forecast Charts
- City-wise Risk Assessment

---

## 🛠 Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Plotly
- Requests
- Joblib
- OpenWeather API

---

## 📂 Project Structure

```
IoT-Environmental-Monitor/
│
├── app.py
├── weather_api.py
├── predictor.py
├── risk_engine.py
├── fetch_data.py
├── train.py
├── requirements.txt
├── README.md
│
├── data/
│   └── environment_dataset.csv
│
└── models/
    └── environment_risk_model.pkl
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/IoT-Environmental-Monitor.git
```

Move into the project folder

```bash
cd IoT-Environmental-Monitor
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📊 Machine Learning Model

Algorithm Used:

- Random Forest Classifier

Features Used:

- City
- Feels Like Temperature
- Humidity
- Pressure
- Wind Speed
- Cloud Cover
- Visibility
- AQI
- Hour
- Month

Target:

- Low Risk
- Medium Risk
- High Risk

---

## 🌐 API

OpenWeather API

- Current Weather API
- Air Pollution API
- 5-Day Forecast API

---

## 📸 Dashboard Preview

(Add screenshots here after uploading to GitHub.)

---

## 🎯 Future Improvements

- Historical Weather Database
- Deep Learning Models
- IoT Sensor Integration
- Email/SMS Alerts
- Docker Deployment
- Cloud Deployment

---

## 👨‍💻 Author

**Amaan Abbasi**

LinkedIn: https://linkedin.com/in/amaan-abbasi-b84b19236

GitHub: https://github.com/amaannasir1728

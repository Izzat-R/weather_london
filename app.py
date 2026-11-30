from fastapi import FastAPI
import pandas as pd
import joblib
import requests

from datetime import date, timedelta

app = FastAPI()

model = joblib.load("model.pkl")


@app.get("/")
def home():

    return {
        "message": "Rain Prediction API"
    }


@app.get("/predict")
def predict_tomorrow():

    tomorrow = date.today() + timedelta(days=1)

    url = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude=51.5072"
        "&longitude=-0.1276"
        "&daily="
        "temperature_2m_max,"
        "precipitation_probability_max,"
        "wind_speed_10m_max"
        "&timezone=Europe/London"
        "&forecast_days=2"
    )

    forecast = requests.get(url).json()

    temperature = forecast["daily"]["temperature_2m_max"][1]

    windspeed = forecast["daily"]["wind_speed_10m_max"][1]

    rain_yesterday = 0

    humidity = 80

    pressure = 1012

    X = pd.DataFrame({
        "temperature": [temperature],
        "humidity": [humidity],
        "pressure": [pressure],
        "windspeed": [windspeed],
        "rain_yesterday": [rain_yesterday]
    })

    prediction = int(
        model.predict(X)[0]
    )

    probability = float(
        model.predict_proba(X)[0][1]
    )

    return {
        "date": str(tomorrow),
        "temperature": temperature,
        "windspeed": windspeed,
        "prediction": prediction,
        "chance_of_rain_percent":
            round(probability * 100, 2)
    }

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import pandas as pd
import joblib
import requests
from datetime import date, timedelta

app = FastAPI()

model = joblib.load("model.pkl")


def get_prediction():

    tomorrow = date.today() + timedelta(days=1)

    url = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude=51.5072"
        "&longitude=-0.1276"
        "&daily="
        "temperature_2m_max,"
        "wind_speed_10m_max,"
        "precipitation_probability_max"
        "&timezone=Europe/London"
        "&forecast_days=2"
    )

    forecast = requests.get(url).json()

    temperature = forecast["daily"]["temperature_2m_max"][1]
    windspeed = forecast["daily"]["wind_speed_10m_max"][1]

    # Replace these with actual forecast values later if available
    humidity = 80
    pressure = 1012
    rain_yesterday = 0

    X = pd.DataFrame({
        "temperature": [temperature],
        "humidity": [humidity],
        "pressure": [pressure],
        "windspeed": [windspeed],
        "rain_yesterday": [rain_yesterday]
    })

    prediction = int(model.predict(X)[0])
    probability = float(model.predict_proba(X)[0][1])

    return {
        "date": str(tomorrow),
        "temperature": temperature,
        "humidity": humidity,
        "pressure": pressure,
        "windspeed": windspeed,
        "prediction": prediction,
        "chance_of_rain": round(probability * 100, 2)
    }


@app.get("/", response_class=HTMLResponse)
def home():

    data = get_prediction()

    result = "🌧️ Rain Expected" if data["prediction"] == 1 else "☀️ No Rain Expected"

    return f"""
    <html>
    <head>
        <title>London Rain Predictor</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f6f9;
                text-align: center;
                margin-top: 50px;
            }}

            .card {{
                background: white;
                width: 500px;
                margin: auto;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
            }}

            h1 {{
                color: #1f4e79;
            }}

            .prediction {{
                font-size: 28px;
                font-weight: bold;
                margin-top: 20px;
            }}

            .details {{
                font-size: 18px;
                margin: 10px 0;
            }}
        </style>
    </head>

    <body>

        <div class="card">

            <h1>🌦️ London Rain Predictor</h1>

            <h2>Date: {data["date"]}</h2>

            <div class="prediction">
                {result}
            </div>

            <br>

            <div class="details">
                Temperature: {data["temperature"]} °C
            </div>

            <div class="details">
                Humidity: {data["humidity"]} %
            </div>

            <div class="details">
                Pressure: {data["pressure"]} hPa
            </div>

            <div class="details">
                Wind Speed: {data["windspeed"]} km/h
            </div>

            <div class="details">
                Chance of Rain: {data["chance_of_rain"]} %
            </div>

        </div>

    </body>
    </html>
    """


@app.get("/predict")
def predict():

    return get_prediction()

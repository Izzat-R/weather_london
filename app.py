from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import joblib

app = FastAPI()

# Load trained model
model = joblib.load("model.pkl")


class WeatherInput(BaseModel):
    temperature: float
    humidity: float
    pressure: float
    windspeed: float


@app.get("/")
def home():
    return HTMLResponse("""
    <html>
        <head>
            <title>London Rain Predictor</title>
        </head>
        <body>
            <h1>London Rain Predictor</h1>
            <p>API is running.</p>
            <p>Go to <a href="/docs">/docs</a> to test predictions.</p>
        </body>
    </html>
    """)


@app.post("/predict")
def predict(weather: WeatherInput):

    features = [[
        weather.temperature,
        weather.humidity,
        weather.pressure,
        weather.windspeed
    ]]

    prediction = model.predict(features)
    probability = model.predict_proba(features)

    return {
        "rain_tomorrow": bool(prediction[0]),
        "probability": round(probability[0][1] * 100, 2)
    }

from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

model = joblib.load(
    "model.pkl"
)

class WeatherInput(BaseModel):

    temperature: float
    humidity: float
    pressure: float
    windspeed: float


@app.post("/predict")

def predict(weather: WeatherInput):

    prediction = model.predict([
        [
        weather.temperature,
        weather.humidity,
        weather.pressure,
        weather.windspeed
        ]
    ])

    probability = model.predict_proba([
        [
        weather.temperature,
        weather.humidity,
        weather.pressure,
        weather.windspeed
        ]
    ])

    return {
        "rain_tomorrow":
            bool(prediction[0]),

        "probability":
            round(
                probability[0][1] * 100,
                2
            )
    }

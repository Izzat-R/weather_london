import pandas as pd
import joblib
import psycopg2

from sklearn.ensemble import RandomForestClassifier
from sqlalchemy import create_engine


DATABASE_URL="postgresql://rain_london_user:wXUdyjgIiyqytRNtN3admGYeBBTcvNkh@dpg-dc690367bikc739nsp8g-a.oregon-postgres.render.com/rain_london"

conn = psycopg2.connect(DATABASE_URL)
cur = conn.cursor()
#engine = create_engine(DATABASE_URL)


df = pd.read_sql(
    """
    SELECT
    temperature,
    humidity,
    pressure,
    windspeed,
    rain
    FROM weather_data
    """,
    conn
)

X = df[
[
"temperature",
"humidity",
"pressure",
"windspeed"
]
]

y = df["rain"]

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X,y)

joblib.dump(
    model,
    "model.pkl"
)

print("trained")

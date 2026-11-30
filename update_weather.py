import requests
import psycopg2

DATABASE_URL="postgresql://rain_london_user:wXUdyjgIiyqytRNtN3admGYeBBTcvNkh@dpg-dc690367bikc739nsp8g-a.oregon-postgres.render.com/rain_london"

conn = psycopg2.connect(DATABASE_URL)
cur = conn.cursor()

url = (
    "https://archive-api.open-meteo.com/v1/archive"
    "?latitude=51.5072"
    "&longitude=-0.1276"
    "&start_date=2025-01-01"
    "&end_date=2025-12-31"
    "&daily="
    "temperature_2m_mean,"
    "relative_humidity_2m_mean,"
    "surface_pressure_mean,"
    "wind_speed_10m_max,"
    "precipitation_sum"
    "&timezone=Europe/London"
)

response = requests.get(url)

data = response.json()

for i in range(
    len(data["daily"]["time"])
):

    rain = 1

    if data["daily"]["rain_sum"][i] == 0:
        rain = 0

    cur.execute(
        """
        INSERT INTO weather_data
        (
        date,
        temperature,
        humidity,
        pressure,
        windspeed,
        rain
        )
        VALUES (%s,%s,%s,%s,%s,%s)
        """,
        (
        data["daily"]["time"][i],
        data["daily"]["temperature_2m_mean"][i],
        data["daily"]["relative_humidity_2m_mean"][i],
        data["daily"]["pressure_msl_mean"][i],
        data["daily"]["wind_speed_10m_mean"][i],
        rain
        )
    )

conn.commit()
cur.close()
conn.close()

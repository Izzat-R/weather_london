import psycopg2
import os
DATABASE_URL="postgresql://rain_london_user:wXUdyjgIiyqytRNtN3admGYeBBTcvNkh@dpg-dc690367bikc739nsp8g-a.oregon-postgres.render.com/rain_london"
conn = psycopg2.connect(DATABASE_URL)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS weather_data (
    id SERIAL PRIMARY KEY,
    date DATE,
    temperature FLOAT,
    humidity FLOAT,
    pressure FLOAT,
    windspeed FLOAT,
    rain INTEGER
)
""")

conn.commit()

cur.close()
conn.close()

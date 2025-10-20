import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# 1️⃣ Recupera dati meteo da Open-Meteo per Roma
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 41.9,   # Roma
    "longitude": 12.5,
    "hourly": ["temperature_2m", "relative_humidity_2m", "windspeed_10m"],
    "timezone": "Europe/Rome"
}
response = requests.get(url, params=params)
data = response.json()

# 2️⃣ Crea un DataFrame con i dati orari
df = pd.DataFrame({
    "time": pd.to_datetime(data["hourly"]["time"]),
    "temperature_2m": data["hourly"]["temperature_2m"],
    "relative_humidity_2m": data["hourly"]["relative_humidity_2m"],
    "windspeed_10m": data["hourly"]["windspeed_10m"]
})

# 3️⃣ Calcola le date di oggi e domani
today = datetime.now().date()
tomorrow = today + timedelta(days=1)

# 4️⃣ Filtra solo le righe della giornata di domani
df_tomorrow = df[df["time"].dt.date == tomorrow]

# 5️⃣ Mostra dati e statistiche
print(f"\n📅 Dati meteo per Roma – {tomorrow}")
print(df_tomorrow.head())
print("\n📊 Statistiche descrittive:")
print(df_tomorrow.describe())

# 6️⃣ Visualizza il grafico
plt.figure(figsize=(10,5))
plt.plot(df_tomorrow["time"], df_tomorrow["temperature_2m"], label="Temperatura (°C)", color='red')
plt.plot(df_tomorrow["time"], df_tomorrow["relative_humidity_2m"], label="Umidità (%)", color='blue')
plt.title(f"Andamento meteo per Roma – {tomorrow}")
plt.xlabel("Ora")
plt.ylabel("Valori")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

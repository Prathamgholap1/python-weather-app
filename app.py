import requests
import tkinter as tk

def get_weather():

    city = city_entry.get()

    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    geo_data = requests.get(geo_url).json()

    try:
        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]
    except:
        result_label.config(text="City not found")
        return

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&hourly=relativehumidity_2m,cloudcover&daily=sunrise,sunset"
    weather_data = requests.get(weather_url).json()

    aqi_url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&current=us_aqi"
    aqi_data = requests.get(aqi_url).json()

    temp = weather_data["current_weather"]["temperature"]
    wind = weather_data["current_weather"]["windspeed"]
    humidity = weather_data["hourly"]["relativehumidity_2m"][0]
    cloud = weather_data["hourly"]["cloudcover"][0]

    sunrise = weather_data["daily"]["sunrise"][0]
    sunset = weather_data["daily"]["sunset"][0]

    aqi = aqi_data["current"]["us_aqi"]

    result_label.config(
        text=f"""
📍 City: {city}

🌡 Temperature: {temp} °C
💨 Wind Speed: {wind} km/h
💧 Humidity: {humidity} %

☁ Cloud Cover: {cloud} %

🌅 Sunrise: {sunrise[-5:]}
🌇 Sunset: {sunset[-5:]}

🌫 AQI: {aqi}
""")

# GUI
app = tk.Tk()
app.title("Weather Dashboard")
app.geometry("350x400")
app.configure(bg="#1e3d59")

title = tk.Label(
    app,
    text="Weather Dashboard",
    font=("Arial",18,"bold"),
    bg="#1e3d59",
    fg="white"
)
title.pack(pady=10)

city_entry = tk.Entry(
    app,
    font=("Arial",12)
)
city_entry.pack(pady=10)

search_btn = tk.Button(
    app,
    text="Get Weather",
    font=("Arial",12),
    bg="#ff6e40",
    fg="white",
    command=get_weather
)
search_btn.pack(pady=10)

result_label = tk.Label(
    app,
    text="",
    font=("Arial",11),
    bg="#1e3d59",
    fg="white",
    justify="left"
)
result_label.pack(pady=10)

app.mainloop()
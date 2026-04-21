import requests
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np
import random

# ---------------------------
# ENTER YOUR API KEY
# ---------------------------
API_KEY = "e7c831d33965f933bc6ab5b08c6a2569"

# Store temperature data
temperature_data = []

# ---------------------------
# Fetch Weather Function
# ---------------------------
def get_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showerror("Error", "Please enter a city name")
        return

    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data["cod"] != "200":
        messagebox.showerror("Error", "City not found")
        return

    # Current Weather
    current = data["list"][0]
    temp = current["main"]["temp"]
    humidity = current["main"]["humidity"]
    pressure = current["main"]["pressure"]
    weather_desc = current["weather"][0]["description"].title()

    # ---------------------------
    # Generate 30 days data (simulation)
    # ---------------------------
    temperature_data.clear()
    for i in range(30):
        simulated_temp = temp + random.uniform(-2, 2)
        temperature_data.append(simulated_temp)

    # Tomorrow forecast
    tomorrow = data["list"][8]
    tomorrow_temp = tomorrow["main"]["temp"]
    tomorrow_desc = tomorrow["weather"][0]["description"].title()

    result_label.config(   
        text=f"{city.title()} Weather\n\n"
             f"Temperature: {temp:.2f}°C\n"
             f"Humidity: {humidity}%\n"
             f"Pressure: {pressure} hPa\n"
             f"Condition: {weather_desc}\n\n"
             f"Tomorrow:\n"
             f"Temperature: {tomorrow_temp:.2f}°C\n"
             f"Condition: {tomorrow_desc}"
    )

# ---------------------------
# GRAPH FUNCTION
# ---------------------------
def show_graph():
    if len(temperature_data) == 0:
        messagebox.showerror("Error", "Please fetch weather first")
        return

    days = np.arange(len(temperature_data))

    # Curve Fitting (y = mx + c)
    m, c = np.polyfit(days, temperature_data, 1)
    predicted = m * days + c

    # Future prediction (next 5 days)
    future_days = np.arange(len(temperature_data), len(temperature_data) + 5)
    future_pred = m * future_days + c

    plt.figure()

    # Actual data
    plt.plot(days, temperature_data, marker='o', label="Actual Data")

    # Trend line
    plt.plot(days, predicted, linestyle='--', label="Trend Line")

    # Future prediction
    plt.plot(future_days, future_pred, marker='x', label="Predicted Data")

    plt.title("Temperature Analysis & Prediction")
    plt.xlabel("Days")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.grid()

    plt.show()

# ---------------------------
# GUI Design
# ---------------------------
root = tk.Tk()
root.title("Smart Weather App")
root.geometry("450x550")
root.config(bg="Sky blue")

title_label = tk.Label(
    root,
    text="Smart Weather Forecast",
    font=("Helvetica", 18, "bold"),
    #bg="pink",
    fg="black"
)
title_label.pack(pady=20)

city_entry = tk.Entry(
    root,
    font=("Helvetica", 14),
    justify="center"
)
city_entry.pack(pady=10)

search_button = tk.Button(
    root,
    text="Get Weather",
    font=("Helvetica", 12, "bold"),
    bg="red",
    fg="white",
    padx=10,
    pady=5,
    command=get_weather
)
search_button.pack(pady=10)

graph_button = tk.Button(
    root,
    text="Show Analysis Graph",
    font=("Helvetica", 12, "bold"),
    bg="green",
    fg="white",
    command=show_graph
)
graph_button.pack(pady=10)

result_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 12),
    bg="skyblue",
    fg="black",
    justify="left"
)
result_label.pack(pady=20)

root.mainloop()
import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_KEY = "YOUR_API_KEY_HERE"

# Convert temperature
def convert_temp(temp, unit):
    if unit == "C":
        return temp - 273.15
    else:
        return (temp - 273.15) * 9/5 + 32

# Get current weather
def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    return requests.get(url).json()

# Get 5-day forecast
def get_forecast(city):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}"
    return requests.get(url).json()

# Streamlit UI
st.title("🌦️ Real-Time Weather App")

city = st.text_input("Enter City Name", "Surat")

unit = st.radio("Select Unit", ["C", "F"])

if st.button("Get Weather"):
    data = get_weather(city)

    if data.get("cod") != 200:
        st.error("City not found!")
    else:
        temp = convert_temp(data["main"]["temp"], unit)
        humidity = data["main"]["humidity"]
        weather_desc = data["weather"][0]["description"]

        st.subheader(f"Weather in {city}")
        st.write(f"🌡 Temperature: {temp:.2f} °{unit}")
        st.write(f"💧 Humidity: {humidity}%")
        st.write(f"🌥 Condition: {weather_desc}")

        # Dynamic Icon
        if "rain" in weather_desc:
            st.image("https://cdn-icons-png.flaticon.com/512/1163/1163657.png")
        elif "cloud" in weather_desc:
            st.image("https://cdn-icons-png.flaticon.com/512/414/414825.png")
        else:
            st.image("https://cdn-icons-png.flaticon.com/512/869/869869.png")

        # Forecast
        forecast_data = get_forecast(city)

        dates = []
        temps = []

        for item in forecast_data["list"]:
            dates.append(item["dt_txt"])
            temps.append(convert_temp(item["main"]["temp"], unit))

        df = pd.DataFrame({
            "Date": dates,
            "Temperature": temps
        })

        st.subheader("📈 5-Day Forecast")

        fig, ax = plt.subplots()
        ax.plot(df["Date"][:20], df["Temperature"][:20])
        plt.xticks(rotation=45)

        st.pyplot(fig)
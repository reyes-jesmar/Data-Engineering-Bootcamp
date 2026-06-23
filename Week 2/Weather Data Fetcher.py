#Weather Data Fetcher

import requests

API_KEY = "31cf7d50357ae1e64e2b4a51583886cf"
CITY = input("Enter city: ")
URL = (
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?q={CITY}&appid={API_KEY}&units=metric"
)

response = requests.get(URL)
data = response.json()

if response.status_code == 200:
    city = data['name']
    temperature = data['main']['temp']
    humidity = data['main']['humidity']
    description = data['weather'][0]['description']
    
    print(f"\nWeather in City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Weather Description: {description}")
    
else:
    print(f"City {CITY} not found. Please check the city name and try again.")
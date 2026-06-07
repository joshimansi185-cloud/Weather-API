import requests

api_key = "1f47a3df7b4d2d96ab94aa96c94843aa"

city = input("Enter City Name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
response = requests.get(url)

data = response.json()
if data["cod"] != 200:
    print("City not found!")
    exit()

print("\n----- Weather Report -----")

print("City:", data["name"])
print("Temperature:", data["main"]["temp"], "°C")
print("Weather:", data["weather"][0]["description"])
print("Feels Like:", data["main"]["feels_like"], "°C")
print("Humidity:", data["main"]["humidity"], "%")
print("Wind Speed:", data["wind"]["speed"], "m/s")










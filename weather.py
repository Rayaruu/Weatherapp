
import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("API_KEY")
from colorama import Fore, Back, Style, init
init(autoreset=True)


input_city=input("Enter the city name: ")
print(f"Fetching weather for {input_city}:")
try:
    response=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={input_city}&appid={api_key}&units=metric")
    data=response.json()
    if data['cod'] != 200:
        print("City not found, please try again")
    else:
        print(f"{Fore.MAGENTA}╔══════════════════════════╗{Style.RESET_ALL}")
        print(f"{Fore.MAGENTA}║       WEATHER APP        ║{Style.RESET_ALL}")
        print(f"{Fore.MAGENTA}╚══════════════════════════╝{Style.RESET_ALL}")
        print(f"{Fore.CYAN}😎 Current Weather in {input_city}:{Style.RESET_ALL}")
        print(f"{Fore.LIGHTBLUE_EX}📍 City: {input_city}")
        print(f"{Fore.LIGHTMAGENTA_EX}🌡️ Temperature: {data['main']['temp']}°C")
        print(f"{Fore.LIGHTMAGENTA_EX}💧 Humidity: {data['main']['humidity']}%")
        print(f"{Fore.LIGHTMAGENTA_EX}☁️  Description: {data['weather'][0]['description']}")
        print(f"{Fore.LIGHTMAGENTA_EX}💨 Wind Speed: {data['wind']['speed']} m/s")
        print(f"{Fore.LIGHTMAGENTA_EX}🌫️  Cloudiness: {data['clouds']['all']}%")
        print(f"{Fore.LIGHTMAGENTA_EX}🔽 Pressure: {data['main']['pressure']} hPa")
        print(f"{Fore.LIGHTMAGENTA_EX}👀 Visibility: {data['visibility']} meters")

except:
    print("Error fetching data, please check your internet connection and try again.")


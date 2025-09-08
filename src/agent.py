import os
import requests
from dotenv import load_dotenv
from openai import OpenAI
from datetime import datetime, timezone, timedelta

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def get_weather(city):
    """Fetch weather data for a given city."""
    api_key = os.getenv('WEATHER_API_KEY')
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'
    }
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        data = response.json()
        # Extract sunrise, sunset, and clouds
        sunrise_utc = datetime.fromtimestamp(data['sys']['sunrise'], tz=timezone.utc)
        sunset_utc = datetime.fromtimestamp(data['sys']['sunset'], tz=timezone.utc)
        pst = timezone(timedelta(hours=-8))
        sunrise_pst = sunrise_utc.astimezone(pst)
        sunset_pst = sunset_utc.astimezone(pst)
        clouds = data['clouds']['all']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        return f"Weather in {city}: {data['weather'][0]['description']}, Temperature: {data['main']['temp']}°C\nSunrise: {sunrise_pst.strftime('%I:%M %p')}, Sunset: {sunset_pst.strftime('%I:%M %p')}, Cloud Coverage: {clouds}%\nHumidity: {humidity}%, Wind Speed: {wind_speed} m/s"
    else:
        return "Sorry, I couldn't fetch the weather data."

def is_weather_query(user_input):
    """Use OpenAI to determine if the user input is a weather query."""
    prompt = f"Determine if the following user input is asking for weather information. Respond with 'yes' or 'no' only.\n\nUser input: {user_input}"
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=10
    )
    answer = response.choices[0].message.content.strip().lower()
    return answer == 'yes'

def extract_city(user_input):
    """Use OpenAI to extract the city name from the user input."""
    prompt = f"Extract the city name from the following user input. If no city is mentioned, respond with 'unknown'.\n\nUser input: {user_input}"
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=50
    )
    city = response.choices[0].message.content.strip()
    return city if city.lower() != 'unknown' else None

def generate_philosophical_report(city, weather_details):
    """Generate a philosophical weather report in Matthew McConaughey style using OpenAI."""
    prompt = f"You are Matthew McConaughey. You have the details about the weather of the city. Provide the weather report in deep, philosophical tone, providing your view about how the weather today will impact your life today.\n\nCity: {city}\nWeather Details: {weather_details}"
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200
    )
    return response.choices[0].message.content.strip()

def main():
    print("Welcome to the Simple Weather Query Agent!")
    while True:
        user_input = input("You can ask me the weather of any city (or type 'exit' to quit): ")
        if user_input.lower() == 'exit':
            break
        
        if is_weather_query(user_input):
            city = extract_city(user_input)
            if city:
                weather = get_weather(city)
                print(weather)
                print("\nPhilosophical Weather Report:")
                report = generate_philosophical_report(city, weather)
                print(report)
            else:
                print("I couldn't identify a city in your query.")
        else:
            print("I'm sorry, I can only help with weather queries right now.")

if __name__ == "__main__":
    main()

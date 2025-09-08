# Philosophical Weather Companion

An agentic AI project that combines practical weather data with philosophical insights, using OpenAI's GPT model to interpret queries, fetch weather from OpenWeatherMap, and deliver reports in Matthew McConaughey's signature style.

## Features

- Interprets user input to determine if it's a weather-related query using AI
- Extracts city names from queries using OpenAI
- Fetches real-time weather data including temperature, sunrise/sunset (in PST), cloud coverage, humidity, and wind speed
- Provides a philosophical weather report in Matthew McConaughey's voice, reflecting on how the weather impacts life
- Simple command-line interface

## Setup

1. Clone this repository:
   ```
   git clone https://github.com/darsh94/simple-weather-query-agent.git
   cd simple-weather-query-agent
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Get API keys:
   - **OpenAI API Key**: Sign up at [OpenAI](https://platform.openai.com/) and generate an API key.
   - **OpenWeatherMap API Key**: Sign up at [OpenWeatherMap](https://openweathermap.org/api) and get a free API key.

4. Create a `.env` file in the root directory and add your API keys:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   WEATHER_API_KEY=your_weather_api_key_here
   ```

## Usage

Run the agent:
```
python src/agent.py
```

Example interaction:
```
Welcome to the Simple Weather Query Agent!
You can ask me the weather of any city (or type 'exit' to quit): What's the weather like in New York?
Weather in New York: clear sky, Temperature: 19.57°C
Sunrise: 06:30 AM, Sunset: 07:15 PM, Cloud Coverage: 0%
Humidity: 65%, Wind Speed: 3.5 m/s

Philosophical Weather Report:
Alright, alright, alright. In the city of New York, where the sun rises at 06:30 AM and sets at 07:15 PM, with clear skies and a temperature of 19.57°C, I find myself contemplating the deeper currents of existence. This weather, my friend, it's like a gentle reminder that life is full of ups and downs, just like the wind that blows through the streets. Today, with the clouds parting and the humidity settling in, I feel a sense of clarity washing over me, urging me to embrace the moment and live it fully.
```

## Project Structure

- `src/agent.py`: Main agent script
- `requirements.txt`: Python dependencies
- `tests/`: Directory for test files (to be implemented)
- `.env`: Environment variables (not committed to version control)

## Future Enhancements

- Add support for multiple AI personas or customizable philosophical styles
- Implement conversation history for multi-turn interactions
- Add error handling and retries for API calls
- Create a web interface or integrate with messaging platforms
- Support for more weather parameters or forecasts

## License

This project is for educational purposes. Please check the terms of service for the APIs used.

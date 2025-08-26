import requests
import json

# Function to get the weather data from the API
def get_weather(api_key, city):
    # Base URL for the OpenWeatherMap API
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    # Sending a GET request to the OpenWeatherMap API
    response = requests.get(url)

    # If the response is successful (status code 200)
    if response.status_code == 200:
        data = response.json()

        # Extract relevant weather data from the response
        city_name = data['name']
        country = data['sys']['country']
        temperature = data['main']['temp']
        weather_description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        wind_speed = data['wind']['speed']

        # Display the weather data
        print(f"Weather in {city_name}, {country}:")
        print(f"Temperature: {temperature}°C")
        print(f"Weather: {weather_description.capitalize()}")
        print(f"Humidity: {humidity}%")
        print(f"Pressure: {pressure} hPa")
        print(f"Wind Speed: {wind_speed} m/s")

    else:
        print("Error: City not found or API request failed.")

# Main function to run the program
def main():
    # Your OpenWeatherMap API key
    api_key = "your_api_key_here"  # Replace with your own API key

    # Get city name from the user
    city = input("Enter city name: ")

    # Call the get_weather function
    get_weather(api_key, city)

if __name__ == "__main__":
    main()

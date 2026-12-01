import json
from pathlib import Path

# loccate the raw date (data/raw) folder by unsing the Path library
raw_data_dir = Path("data/raw")

# find the JSON files in the raw data directory
weather_json_files = sorted(raw_data_dir.glob("berlin_weather_*.json"))

# checking the avaiability of JSON fils
# if not found, through a message
# if found, first read the file and follows furter steps
if not weather_json_files:
    print("No weather data found")
else:
    weather_latest_file = weather_json_files[-1]
    print(f"Reading file: {weather_latest_file}")

    # load the JSON file into python
    with weather_latest_file.open("r", encoding="utf-8") as file:
            data =  json.load(file)

    def transform_weather_data(data, city_name):

        current = data.get("current", {})

        clean_weather = {
            "city": city_name,
            "latitude": data.get("latitude"),
            "longitude": data.get("longitude"),
            "observation_time": current.get("time"),
            "temperature_c": current.get("temperature_2m"),
            "humidity_pct": current.get("relative_humidity_2m"),
            "feels_like_c": current.get("apparent_temperature"),
            "precipitation_mm": current.get("precipitation"),
            "weather_code": current.get("weather_code"),
            "wind_speed_kmh": current.get("wind_speed_10m")
        }

        return clean_weather

if __name__ == __main()__
     

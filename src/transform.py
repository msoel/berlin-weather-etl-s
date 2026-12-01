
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
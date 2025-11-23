import requests

def get_climate(lat: float, lon: float):
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true"
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code != 200:
        return None
    
    data = response.json()
    
    if "current_weather" not in data:
        return None
    
    return data["current_weather"]
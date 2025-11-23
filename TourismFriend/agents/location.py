import requests

def get_coords(place: str):
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": place,
        "format": "json",
        "limit": 1
    }

    headers = {
        "User-Agent": "Inkle-AI-Agent/1.0"
    }
    
    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code != 200:
        return None
    
    data = response.json()
    
    if len(data) == 0:
        return None
    
    return {
        "lat": float(data[0]["lat"]),
        "lon": float(data[0]["lon"])
    }

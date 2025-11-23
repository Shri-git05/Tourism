import requests

def get_touristplaces(lat: float, lon: float):
    overpass_url = "https://overpass-api.de/api/interpreter"

    # Improved Overpass Query:
    query = f"""
    [out:json][timeout:25];
    (
      node["tourism"](around:5000,{lat},{lon});
      way["tourism"](around:5000,{lat},{lon});
      relation["tourism"](around:5000,{lat},{lon});
    );
    out center 10;
    """

    headers = {
        "User-Agent": "Inkle-AI-Agent/1.0"
    }

    response = requests.post(overpass_url, data=query, headers=headers)

    if response.status_code != 200:
        return []

    data = response.json()

    results = []
    for element in data.get("elements", []):
        name = element.get("tags", {}).get("name", None)
        if not name:
            continue

        # node has lat/lon
        if "lat" in element and "lon" in element:
            results.append({
                "name": name,
                "lat": element["lat"],
                "lon": element["lon"]
            })
        # way & relation use center
        elif "center" in element:
            results.append({
                "name": name,
                "lat": element["center"]["lat"],
                "lon": element["center"]["lon"]
            })

    return results[:5]

from agents.query_parser import extract_place, needs_weather, needs_places
from agents.beautify import format_response
from agents.location import get_coords
from agents.climate import get_climate
from agents.places import get_touristplaces

def tourism_agent(query: str):

    # 1. Extract place from user input
    place = extract_place(query)
    if place is None:
        return "I could not understand the place you're referring to."

    # 2. Detect what the user wants
    want_weather = needs_weather(query)
    want_places = needs_places(query)

    # 3. Get latitude + longitude from geocoding agent
    coords = get_coords(place)
    if coords is None:
        return f"I don't know if the place {place} exists."

    # Extract lat/lon (THIS WAS MISSING)
    lat = coords["lat"]
    lon = coords["lon"]

    # 4. Call child agents conditionally
    weather = get_climate(lat, lon) if want_weather else None
    places = get_touristplaces(lat, lon) if want_places else None

    # 5. Beautify + Format natural language response
    result = format_response(
        place,
        weather,
        places,
        want_weather,
        want_places
    )

    return result

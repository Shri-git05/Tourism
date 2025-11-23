def format_response(place, weather, places, want_weather, want_places):
    final = ""

    if want_weather and weather:
        temp = weather["temperature"]
        wind = weather["windspeed"]
        final += f"In {place} it's currently {temp}°C with winds of {wind} km/h. "

    if want_places and places:
        final += f"And these are the places you can visit:\n"
        for p in places:
            final += f"- {p['name']}\n"

    if not want_weather and not want_places:
        final = f"In {place} these are the places you can visit:\n"
        for p in places:
            final += f"- {p['name']}\n"

    return final.strip()

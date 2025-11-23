import re

import re

def extract_place(query: str):
    text = query.lower()

    # Patterns like:
    # "go to <place>"
    # "going to <place>"
    # "travel to <place>"
    # "in <place>"
    # "visit <place>"
    patterns = [
        r"go to ([A-Za-z ]+)",
        r"going to ([A-Za-z ]+)",
        r"travel to ([A-Za-z ]+)",
        r"in ([A-Za-z ]+)",
        r"visit ([A-Za-z ]+)",
        r"at ([A-Za-z ]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, query, re.IGNORECASE)
        if match:
            place = match.group(1).strip()
            # Return first capitalized token after cleaning
            place = place.split()[0].capitalize()
            return place

    return None


def needs_weather(query: str):
    return any(word in query.lower() for word in [
        "temperature", "weather", "rain", "hot", "cold", "climate"
    ])

def needs_places(query: str):
    query = query.lower()

    # Only detect places if user explicitly asks
    keywords = [
        "visit",
        "places",
        "attractions",
        "plan my trip",
        "trip plan",
        "where can i go",
        "what can i visit",
        "tourist spots",
        "things to do"
    ]

    return any(k in query for k in keywords)


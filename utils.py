import re
import requests
from datetime import datetime

# Disaster keywords help determine the type of event from raw text.
DISASTER_KEYWORDS = {
    "Flood": ["flood", "floods", "water", "rain", "overflow", "deluge", "submerged"],
    "Earthquake": ["earthquake", "tremor", "quake", "seismic", "aftershock", "collapsed", "shaking"],
    "Cyclone": ["cyclone", "storm", "hurricane", "typhoon", "wind", "gust", "landfall"],
    "Wildfire": ["fire", "wildfire", "forest fire", "blaze", "smoke", "burning", "flames"],
    "Landslide": ["landslide", "mudslide", "rockslide", "erosion", "slide", "blocked road"],
}

SEVERITY_KEYWORDS = [
    "trapped",
    "emergency",
    "severe",
    "collapsed",
    "injured",
    "urgent",
    "critical",
    "missing",
    "danger",
    "panic",
    "fatal",
    "sinking",
    "explosion",
]

MEDIUM_KEYWORDS = [
    "warning",
    "damage",
    "affected",
    "hazard",
    "high",
    "evacuate",
    "power outage",
    "cut off",
    "stranded",
    "rising",
    "storm surge",
]

CITY_COORDINATES = {
    "Chennai": (13.0827, 80.2707),
    "Bangalore": (12.9716, 77.5946),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.7041, 77.1025),
    "Hyderabad": (17.3850, 78.4867),
    "Kolkata": (22.5726, 88.3639),
}

DISASTER_ICONS = {
    "Flood": "🌊",
    "Earthquake": "🌎",
    "Cyclone": "🌀",
    "Wildfire": "🔥",
    "Landslide": "🪨",
    "Unknown": "⚠️",
}

SEVERITY_COLORS = {
    "Low": "#16a34a",
    "Medium": "#f97316",
    "High": "#dc2626",
    "Unknown": "#64748b",
}

PEOPLE_RISK_TABLE = {
    "Low": (10, 50),
    "Medium": (50, 200),
    "High": (200, 1000),
}

RESOURCE_ALLOCATIONS = {
    "Flood": {
        "Low": ["2 rescue boats", "4 medical teams", "20 food kits", "1 temporary shelter"],
        "Medium": ["5 rescue boats", "8 medical teams", "60 food kits", "3 temporary shelters"],
        "High": ["8 rescue boats", "12 medical teams", "100 food kits", "6 temporary shelters"],
    },
    "Earthquake": {
        "Low": ["2 ambulances", "4 rescue teams", "1 debris removal unit", "1 first-aid station"],
        "Medium": ["5 ambulances", "8 rescue teams", "3 debris removal units", "2 field hospitals"],
        "High": ["10 ambulances", "15 rescue teams", "6 debris removal units", "4 field hospitals"],
    },
    "Cyclone": {
        "Low": ["4 storm shelters", "3 rescue teams", "30 food kits", "2 communication units"],
        "Medium": ["10 storm shelters", "7 rescue teams", "80 food kits", "4 communication units"],
        "High": ["18 storm shelters", "12 rescue teams", "150 food kits", "6 communication units"],
    },
    "Wildfire": {
        "Low": ["3 fire rescue teams", "2 ambulances", "20 safety kits", "1 evacuation lane"],
        "Medium": ["7 fire rescue teams", "5 ambulances", "60 safety kits", "2 evacuation lanes"],
        "High": ["12 fire rescue teams", "10 ambulances", "120 safety kits", "4 evacuation lanes"],
    },
    "Landslide": {
        "Low": ["3 road clearance units", "4 rescue personnel", "15 emergency kits", "1 barrier team"],
        "Medium": ["6 road clearance units", "8 rescue personnel", "40 emergency kits", "2 barrier teams"],
        "High": ["10 road clearance units", "14 rescue personnel", "90 emergency kits", "4 barrier teams"],
    },
    "Unknown": {
        "Low": ["Alert local emergency services", "Monitor updates", "Share exact location"],
        "Medium": ["Activate emergency command", "Deploy rapid assessment team", "Alert nearby responders"],
        "High": ["Deploy full incident response", "Issue evacuation orders", "Coordinate with first responders"],
    },
}


def clean_text(text: str) -> str:
    """Normalize raw text for keyword matching."""
    return re.sub(r"[^a-z0-9 ]+", " ", text.lower())


def classify_disaster(text: str) -> str:
    """Detect the disaster type from a text description."""
    text = clean_text(text)
    counts = {disaster: 0 for disaster in DISASTER_KEYWORDS}

    for disaster, keywords in DISASTER_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                counts[disaster] += text.count(keyword)

    best_type = max(counts, key=counts.get)
    if counts[best_type] == 0:
        return "Unknown"
    return best_type


def predict_severity(text: str) -> str:
    """Predict a severity label based on urgency and impact keywords."""
    text = clean_text(text)
    score = 0

    for keyword in SEVERITY_KEYWORDS:
        if keyword in text:
            score += 2

    for keyword in MEDIUM_KEYWORDS:
        if keyword in text:
            score += 1

    if "minor" in text or "small" in text:
        score = max(score - 1, 0)

    if score >= 5:
        return "High"
    if score >= 2:
        return "Medium"
    return "Low"


def get_disaster_icon(disaster_type: str) -> str:
    """Return a disaster icon or emoji for the disaster type."""
    return DISASTER_ICONS.get(disaster_type, DISASTER_ICONS["Unknown"])


def estimate_people_at_risk(severity_level: str, disaster_type: str) -> int:
    """Estimate the number of people at risk based on severity and disaster type."""
    base_counts = {"Low": 25, "Medium": 110, "High": 420}
    factor = 1.0

    if disaster_type == "Flood":
        factor = 1.05
    elif disaster_type == "Earthquake":
        factor = 1.2
    elif disaster_type == "Cyclone":
        factor = 1.1
    elif disaster_type == "Wildfire":
        factor = 1.15
    elif disaster_type == "Landslide":
        factor = 1.08

    return int(base_counts.get(severity_level, 30) * factor)


def get_severity_color(severity_level: str) -> str:
    """Return a hex color for the severity level."""
    return SEVERITY_COLORS.get(severity_level, SEVERITY_COLORS["Unknown"])


def allocate_resources(disaster_type: str, severity_level: str) -> list[str]:
    """Generate dynamic resource allocation recommendations."""
    allocations = RESOURCE_ALLOCATIONS.get(disaster_type, RESOURCE_ALLOCATIONS["Unknown"])
    return allocations.get(severity_level, allocations["Low"])


def extract_location(text: str) -> str:
    """Detect a known city location from the disaster description."""
    normalized = clean_text(text)
    for name in CITY_COORDINATES:
        if name.lower() in normalized:
            return name
    return "Unknown"


def get_report_location(text: str, selected_city: str) -> str:
    """Return a location for the report, preferring city mentions in text."""
    extracted = extract_location(text)
    return extracted if extracted != "Unknown" else selected_city


def build_report_text(
    disaster_type: str,
    severity_level: str,
    location: str,
    people_at_risk: int,
    emergency_priority: str,
    resource_list: list[str],
    description: str,
) -> str:
    """Create a simple text report for download."""
    lines = [
        "Intelligent Disaster Response System",
        "Emergency Response Report",
        "========================================",
        f"Disaster Type: {disaster_type}",
        f"Severity Level: {severity_level}",
        f"Location: {location}",
        f"Estimated People at Risk: {people_at_risk}",
        f"Emergency Priority: {emergency_priority}",
        "",
        "Recommended Resources:",
    ]
    lines.extend([f"- {item}" for item in resource_list])
    lines.extend(
        [
            "",
            "Summary:",
            f"{description}",
            "",
            "Please share this report with response coordinators and local emergency services.",
        ]
    )
    return "\n".join(lines)


def simulate_weather(city: str) -> dict:
    """Fetch live weather for `city` from OpenWeatherMap.

    Returns a dict with keys: temperature (C), humidity (%), rainfall (mm),
    wind_speed (m/s), condition (str), timestamp (ISO). Returns None on error.
    """
    # This function requires a valid OpenWeatherMap API key passed by the caller.
    raise NotImplementedError("simulate_weather was removed. Use fetch_weather(api_key, city) instead.")


def fetch_weather(api_key: str, city: str) -> dict | None:
    """Fetch current weather from OpenWeatherMap API.

    Example API: http://api.openweathermap.org/data/2.5/weather?q={city}&appid={APIKEY}&units=metric
    """
    if not api_key:
        return None
    base = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}
    try:
        resp = requests.get(base, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        main = data.get("main", {})
        wind = data.get("wind", {})
        rain = data.get("rain", {})
        weather_list = data.get("weather", [])

        temperature = main.get("temp")
        humidity = main.get("humidity")
        # rainfall may be in mm for last 1h or 3h
        rainfall = 0.0
        if isinstance(rain, dict):
            rainfall = float(rain.get("1h", rain.get("3h", 0.0)))

        wind_speed = wind.get("speed", 0.0)
        condition = weather_list[0].get("main") if weather_list else "Unknown"
        timestamp = datetime.utcfromtimestamp(data.get("dt", datetime.utcnow().timestamp())).strftime("%Y-%m-%d %H:%M:%S")

        return {
            "temperature": temperature,
            "humidity": humidity,
            "rainfall": rainfall,
            "wind_speed": wind_speed,
            "condition": condition,
            "timestamp": timestamp,
        }
    except Exception:
        return None


def analyze_weather_risk(weather: dict) -> tuple[str, str, str]:
    """Simple rule-based disaster prediction from weather metrics.

    Returns (predicted_disaster, severity_level, natural_language_summary)
    """
    if not weather:
        return "Unknown", "Low", "No weather data available."

    temp = weather.get("temperature", 0.0)
    hum = weather.get("humidity", 0)
    rain = weather.get("rainfall", 0.0)
    wind = weather.get("wind_speed", 0.0)

    scores = {}

    # Flood risk: rain and humidity
    flood_score = 0
    if rain >= 30 or (hum >= 90 and rain >= 10):
        flood_score = 3
    elif rain >= 10 or (hum >= 85 and rain >= 3):
        flood_score = 2
    elif rain > 0:
        flood_score = 1
    scores["Flood"] = flood_score

    # Cyclone risk: wind speed (m/s)
    cyclone_score = 0
    if wind >= 25:
        cyclone_score = 3
    elif wind >= 15:
        cyclone_score = 2
    elif wind >= 8:
        cyclone_score = 1
    scores["Cyclone"] = cyclone_score

    # Wildfire risk: high temp and low humidity
    wildfire_score = 0
    if temp >= 42 and hum <= 25:
        wildfire_score = 3
    elif temp >= 38 and hum <= 35:
        wildfire_score = 2
    elif temp >= 34 and hum <= 45:
        wildfire_score = 1
    scores["Wildfire"] = wildfire_score

    # Heatwave risk: extreme temp
    heatwave_score = 0
    if temp >= 46:
        heatwave_score = 3
    elif temp >= 40:
        heatwave_score = 2
    elif temp >= 36:
        heatwave_score = 1
    scores["Heatwave"] = heatwave_score

    # Choose highest scoring disaster
    best = max(scores.items(), key=lambda x: x[1])
    predicted, score = best

    if score >= 3:
        severity = "High"
    elif score == 2:
        severity = "Medium"
    elif score == 1:
        severity = "Low"
    else:
        predicted = "Unknown"
        severity = "Low"

    # Build summary
    summary = f"Weather: {temp}°C, Humidity {hum}%, Rain {rain}mm, Wind {wind}m/s."
    if predicted != "Unknown":
        summary += f" Predicted {predicted} risk ({severity}). Immediate suggestions: "
        recs = allocate_resources(predicted, severity)
        summary += ", ".join(recs[:3]) + "."
    else:
        summary += " No significant weather-based disaster risk detected."

    return predicted, severity, summary


def get_recommendations(disaster_type: str) -> list[str]:
    """Return a list of recommended resources for the disaster type."""
    recommendations = {
        "Flood": ["Rescue boats", "Food packets", "Temporary shelter", "Water pumps"],
        "Earthquake": ["Medical team", "Debris removal", "Emergency evacuation", "Search & rescue"],
        "Cyclone": ["Storm shelters", "Communication support", "Evacuation assistance", "Power restoration"],
        "Wildfire": ["Fire rescue teams", "Ambulances", "Safety evacuation", "Smoke control"],
        "Landslide": ["Heavy machinery", "Road clearance", "Evacuation support", "Temporary barriers"],
        "Unknown": ["Alert local emergency services", "Monitor updates", "Share exact location"],
    }
    return recommendations.get(disaster_type, recommendations["Unknown"])


def estimate_rescue_requirement(severity_level: str, disaster_type: str) -> int:
    """Estimate a rough rescue requirement score based on severity and type."""
    base = {
        "Low": 60,
        "Medium": 180,
        "High": 340,
    }.get(severity_level, 100)

    factor = 1.0
    if disaster_type == "Flood":
        factor = 1.1
    elif disaster_type == "Earthquake":
        factor = 1.3
    elif disaster_type == "Wildfire":
        factor = 1.2
    elif disaster_type == "Landslide":
        factor = 1.15
    elif disaster_type == "Cyclone":
        factor = 1.25

    return int(base * factor)


def get_emergency_priority(severity_level: str) -> str:
    """Map severity into an emergency priority label."""
    if severity_level == "High":
        return "Critical"
    if severity_level == "Medium":
        return "Urgent"
    return "Routine"


def build_disaster_map(city: str):
    """Create a simple Folium map with sample city markers."""
    import folium

    latitude, longitude = CITY_COORDINATES.get(city, CITY_COORDINATES["Chennai"])
    disaster_map = folium.Map(location=[latitude, longitude], zoom_start=6, tiles="CartoDB positron")

    for name, coords in CITY_COORDINATES.items():
        folium.CircleMarker(
            location=coords,
            radius=8,
            color="#d9534f" if name == city else "#0275d8",
            fill=True,
            fill_opacity=0.8,
            popup=f"{name}",
        ).add_to(disaster_map)

    folium.Marker([latitude, longitude], popup=f"Selected area: {city}", icon=folium.Icon(color="red", icon="info-sign")).add_to(disaster_map)
    return disaster_map

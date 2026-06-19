"""Weather tools for fetching weather information."""
from typing import Optional


def weather_lookup_tool(latitude: float, longitude: float, location_name: str = "") -> dict:
    """
    Fetch weather information for given coordinates.
    Mock implementation - returns simulated weather data.

    Args:
        latitude: Latitude coordinate
        longitude: Longitude coordinate
        location_name: Optional location name for context

    Returns:
        Dictionary with weather information
    """
    # Mock weather data based on location coordinates
    weather_data = {
        (12.9716, 77.5946): {  # Bangalore
            "temperature": 28,
            "condition": "Partly Cloudy",
            "humidity": 65,
            "wind_speed": 12,
            "description": "Pleasant weather with light winds"
        },
        (37.7749, -122.4194): {  # San Francisco
            "temperature": 18,
            "condition": "Foggy",
            "humidity": 72,
            "wind_speed": 8,
            "description": "Typical San Francisco fog in the morning"
        },
        (40.7128, -74.0060): {  # New York
            "temperature": 22,
            "condition": "Sunny",
            "humidity": 55,
            "wind_speed": 10,
            "description": "Clear sunny day with mild breeze"
        },
        (51.5074, -0.1278): {  # London
            "temperature": 15,
            "condition": "Rainy",
            "humidity": 80,
            "wind_speed": 15,
            "description": "Rainy with cool temperatures"
        },
        (35.6762, 139.6503): {  # Tokyo
            "temperature": 24,
            "condition": "Clear",
            "humidity": 60,
            "wind_speed": 6,
            "description": "Clear skies with comfortable temperature"
        }
    }

    # Find closest match or use default
    coords_tuple = (latitude, longitude)
    if coords_tuple in weather_data:
        data = weather_data[coords_tuple]
    else:
        # Default weather for unknown locations
        data = {
            "temperature": 20,
            "condition": "Unknown",
            "humidity": 50,
            "wind_speed": 5,
            "description": "Weather data not available for this location"
        }

    return {
        "status": "success",
        "location": location_name or f"({latitude}, {longitude})",
        "latitude": latitude,
        "longitude": longitude,
        "weather": data
    }


def weather_by_location_tool(location_name: str) -> dict:
    """
    Fetch weather for a named location (requires location lookup first).

    Args:
        location_name: Name of the location

    Returns:
        Dictionary with weather information
    """
    # Mock location to coordinates mapping
    locations = {
        "Bangalore": (12.9716, 77.5946),
        "San Francisco": (37.7749, -122.4194),
        "New York": (40.7128, -74.0060),
        "London": (51.5074, -0.1278),
        "Tokyo": (35.6762, 139.6503),
    }

    if location_name in locations:
        lat, lon = locations[location_name]
        return weather_lookup_tool(lat, lon, location_name)

    return {
        "status": "not_found",
        "message": f"Weather data not available for location '{location_name}'"
    }


# Tool definitions for Claude tool use
WEATHER_LOOKUP_SCHEMA = {
    "name": "weather_lookup",
    "description": "Get current weather information for given latitude and longitude coordinates",
    "input_schema": {
        "type": "object",
        "properties": {
            "latitude": {
                "type": "number",
                "description": "Latitude coordinate"
            },
            "longitude": {
                "type": "number",
                "description": "Longitude coordinate"
            },
            "location_name": {
                "type": "string",
                "description": "Optional location name for reference"
            }
        },
        "required": ["latitude", "longitude"]
    }
}

WEATHER_BY_LOCATION_SCHEMA = {
    "name": "weather_by_location",
    "description": "Get current weather information for a named location",
    "input_schema": {
        "type": "object",
        "properties": {
            "location_name": {
                "type": "string",
                "description": "Name of the location"
            }
        },
        "required": ["location_name"]
    }
}

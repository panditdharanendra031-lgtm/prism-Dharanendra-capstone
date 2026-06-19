"""Weather Agent - fetches weather information."""
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse
from tools.weather_tools import weather_lookup_tool, weather_by_location_tool


WEATHER_AGENT_PROMPT = """You are the Weather Agent in the PRISM system. Your role is to retrieve
current weather information for locations. You have access to weather data APIs that provide
temperature, conditions, humidity, and wind speed.

When asked about weather, use the appropriate weather tools with location coordinates or location names.
You can integrate with the Location Agent's output to get coordinates for location lookups."""


class WeatherAgent(BaseAgent):
    """Agent for fetching weather information."""

    def __init__(self):
        super().__init__(
            name="WeatherAgent",
            system_prompt=WEATHER_AGENT_PROMPT
        )

    def execute(
        self,
        query: str,
        location_name: Optional[str] = None,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None
    ) -> AgentResponse:
        """
        Execute weather lookup.

        Args:
            query: The user's query
            location_name: Location name to lookup
            latitude: Optional latitude coordinate
            longitude: Optional longitude coordinate

        Returns:
            AgentResponse with weather information
        """
        try:
            # If we have coordinates, use them
            if latitude is not None and longitude is not None:
                result = weather_lookup_tool(latitude, longitude, location_name or "")
            # Otherwise, use location name
            elif location_name:
                result = weather_by_location_tool(location_name)
            else:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning="Need either location name or coordinates to fetch weather",
                    confidence=0.0
                )

            if result["status"] == "success":
                return self.format_response(
                    success=True,
                    data=result,
                    reasoning=f"Successfully fetched weather for {result.get('location', 'location')}",
                    confidence=0.95
                )
            else:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning=result.get("message", "Weather data not available"),
                    confidence=0.5
                )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error fetching weather: {str(e)}",
                confidence=0.0
            )

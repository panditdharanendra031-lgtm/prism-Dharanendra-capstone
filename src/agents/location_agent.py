"""Location Agent - resolves and maps locations."""
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse
from tools.db_tools import location_lookup_tool


LOCATION_AGENT_PROMPT = """You are the Location Agent in the PRISM system. Your role is to resolve
locations to geographic coordinates and provide location context. You can map location names to
their latitude, longitude, and region information.

When asked about a location, use the location_lookup tool to retrieve geographic metadata.
This information is often needed to fetch weather data or coordinate other multi-location queries."""


class LocationAgent(BaseAgent):
    """Agent for resolving and mapping locations."""

    def __init__(self):
        super().__init__(
            name="LocationAgent",
            system_prompt=LOCATION_AGENT_PROMPT
        )

    def execute(self, query: str, location_name: Optional[str] = None) -> AgentResponse:
        """
        Execute location lookup and mapping.

        Args:
            query: The user's query
            location_name: Optional location name to resolve

        Returns:
            AgentResponse with location coordinates
        """
        try:
            if not location_name:
                # Extract location name from query (improved extraction)
                query_lower = query.lower()

                # List of known locations
                known_locations = ["bangalore", "san francisco", "new york", "london", "tokyo"]

                # Try to find known locations in query
                for loc in known_locations:
                    if loc in query_lower:
                        location_name = loc
                        break

                # If not found, try pattern extraction
                if not location_name:
                    # Try to get location from employee lookup results
                    # This will be filled by the orchestrator
                    import re
                    match = re.search(r"works in (.+?)[?.]", query_lower)
                    if match:
                        location_name = match.group(1).strip()

            if not location_name:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning="Could not extract location name from query"
                )

            # Use database tool to lookup location
            result = location_lookup_tool(location_name)

            if result["status"] == "success":
                return self.format_response(
                    success=True,
                    data=result["data"],
                    reasoning=f"Successfully resolved location {result['data']['location']}",
                    confidence=0.95
                )
            else:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning=result.get("message", "Location not found"),
                    confidence=0.5
                )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error resolving location: {str(e)}",
                confidence=0.0
            )

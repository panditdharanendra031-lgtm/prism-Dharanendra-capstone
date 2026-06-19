"""Synthesis Agent - combines results into final response."""
import sys
from pathlib import Path
from typing import Optional, List, Dict, Any

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse


SYNTHESIS_PROMPT = """You are the Synthesis Agent in the PRISM system. Your role is to combine
results from multiple specialist agents into a coherent, natural-language response.

You receive data from:
- Employee Agent: Employee information
- Location Agent: Geographic coordinates and location details
- Weather Agent: Weather conditions for specific locations
- News Agent: Relevant news articles
- RAG Agent: Retrieved documents

Your task is to synthesize these into a clear, complete answer to the user's original query.
Ensure the response is well-organized, accurate, and directly addresses the user's question."""


class SynthesisAgent(BaseAgent):
    """Agent that synthesizes results from multiple agents."""

    def __init__(self):
        super().__init__(
            name="SynthesisAgent",
            system_prompt=SYNTHESIS_PROMPT
        )

    def synthesize_response(
        self,
        query: str,
        agent_results: Dict[str, Any]
    ) -> str:
        """
        Synthesize agent results into natural language response.

        Args:
            query: Original user query
            agent_results: Dictionary of agent responses (can be dict or AgentResponse)

        Returns:
            Synthesized natural language response
        """
        response_parts = []

        # Organize results by agent type
        employee_data = None
        location_data = None
        weather_data = None
        news_data = None

        for agent_name, result in agent_results.items():
            # Handle both dict and AgentResponse objects
            success = False
            data = None

            if isinstance(result, dict):
                success = result.get("success", False)
                data = result.get("data")
            elif hasattr(result, "success"):
                success = result.success
                data = result.data

            if success:
                if "employee" in agent_name.lower():
                    employee_data = data
                elif "location" in agent_name.lower():
                    location_data = data
                elif "weather" in agent_name.lower():
                    weather_data = data
                elif "news" in agent_name.lower():
                    news_data = data

        # Check for statistics data first
        if employee_data and isinstance(employee_data, dict):
            if "statistics" in employee_data:
                # Gender statistics response
                stats = employee_data.get("statistics", {})
                total = employee_data.get("total_employees", 0)

                response_parts.append(
                    f"**Employee Gender Statistics:**\n"
                )
                for gender, count in stats.items():
                    percentage = (count / total * 100) if total > 0 else 0
                    response_parts.append(
                        f"  - {gender}: {count} employee(s) ({percentage:.1f}%)\n"
                    )
                response_parts.append(
                    f"\n**Total Employees**: {total}"
                )
                return "\n".join(response_parts)

        # Build synthesized response
        if employee_data and location_data and weather_data:
            # "What's the weather where X works" pattern
            employee_name = employee_data.get("name", "Unknown")
            location = location_data.get("location", "Unknown")
            weather = weather_data.get("weather", {})

            response_parts.append(
                f"{employee_name} works in {location}. "
                f"The current weather there is {weather.get('condition', 'unknown')} "
                f"with a temperature of {weather.get('temperature', 'N/A')}°C, "
                f"humidity at {weather.get('humidity', 'N/A')}%, "
                f"and wind speed of {weather.get('wind_speed', 'N/A')} km/h. "
                f"{weather.get('description', '')}"
            )

        elif employee_data:
            # Just employee info
            emp = employee_data
            response_parts.append(
                f"**Employee Information:**\n"
                f"  - Name: {emp.get('name', 'N/A')}\n"
                f"  - Department: {emp.get('department', 'N/A')}\n"
                f"  - Location: {emp.get('location', 'N/A')}\n"
                f"  - Email: {emp.get('email', 'N/A')}\n"
                f"  - Phone: {emp.get('phone', 'N/A')}"
            )

        elif location_data:
            # Location info
            loc = location_data
            response_parts.append(
                f"**Location Information:**\n"
                f"  - Location: {loc.get('location', 'N/A')}\n"
                f"  - Latitude: {loc.get('latitude', 'N/A')}\n"
                f"  - Longitude: {loc.get('longitude', 'N/A')}\n"
                f"  - Region: {loc.get('region', 'N/A')}"
            )

        elif weather_data:
            # Weather info
            weather = weather_data.get("weather", {})
            location = weather_data.get("location", "Unknown")
            response_parts.append(
                f"**Weather for {location}:**\n"
                f"  - Condition: {weather.get('condition', 'N/A')}\n"
                f"  - Temperature: {weather.get('temperature', 'N/A')}°C\n"
                f"  - Humidity: {weather.get('humidity', 'N/A')}%\n"
                f"  - Wind Speed: {weather.get('wind_speed', 'N/A')} km/h\n"
                f"  - Description: {weather.get('description', 'N/A')}"
            )

        elif news_data:
            # News info
            articles = news_data.get("articles", [])
            response_parts.append(
                f"**News Articles ({news_data.get('count', 0)} found):**\n"
            )
            for article in articles[:3]:  # Top 3 articles
                response_parts.append(
                    f"  - {article.get('title', 'N/A')} "
                    f"({article.get('source', 'N/A')} on {article.get('date', 'N/A')})\n"
                    f"    {article.get('description', 'N/A')}"
                )

        if not response_parts:
            return "I was unable to retrieve information for your query. Please try again."

        return "\n".join(response_parts)

    def execute(
        self,
        query: str,
        agent_results: Dict[str, AgentResponse]
    ) -> AgentResponse:
        """
        Execute synthesis of agent results.

        Args:
            query: Original user query
            agent_results: Dictionary of responses from specialist agents

        Returns:
            AgentResponse with synthesized response
        """
        try:
            # Check if we have any successful results
            successful_results = {
                k: v for k, v in agent_results.items()
                if isinstance(v, dict) and v.get("success", False)
            }

            if not successful_results:
                return self.format_response(
                    success=False,
                    data={"error": "No successful agent results to synthesize"},
                    reasoning="All specialist agents failed",
                    confidence=0.0
                )

            # Synthesize response
            synthesized_response = self.synthesize_response(query, agent_results)

            # Calculate overall confidence
            confidences = [
                v.get("confidence", 0.5)
                for v in agent_results.values()
                if isinstance(v, dict) and v.get("success", False)
            ]
            overall_confidence = sum(confidences) / len(confidences) if confidences else 0.5

            return self.format_response(
                success=True,
                data={
                    "synthesized_response": synthesized_response,
                    "original_query": query,
                    "agent_results": agent_results
                },
                reasoning="Successfully synthesized results from specialist agents",
                confidence=overall_confidence
            )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error synthesizing response: {str(e)}",
                confidence=0.0
            )

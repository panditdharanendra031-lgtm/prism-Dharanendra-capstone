"""News Agent - searches and retrieves news articles."""
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse
from tools.news_tools import news_search_tool, news_by_category_tool


NEWS_AGENT_PROMPT = """You are the News Agent in the PRISM system. Your role is to search for
and retrieve relevant news articles. You can search by keywords or by category (cinema, technology,
sports, weather, etc.).

When asked for news, use the appropriate news tools to find relevant articles. Provide summaries
of articles and note any important information."""


class NewsAgent(BaseAgent):
    """Agent for searching and retrieving news."""

    def __init__(self):
        super().__init__(
            name="NewsAgent",
            system_prompt=NEWS_AGENT_PROMPT
        )

    def execute(
        self,
        query: str,
        search_query: Optional[str] = None,
        category: Optional[str] = None
    ) -> AgentResponse:
        """
        Execute news search or category lookup.

        Args:
            query: The user's query
            search_query: Optional search keywords
            category: Optional news category

        Returns:
            AgentResponse with news articles
        """
        try:
            # If category is specified, search by category
            if category:
                result = news_by_category_tool(category)
            # Otherwise search by query
            elif search_query:
                result = news_search_tool(search_query, category or "")
            else:
                # Try to extract from query
                if "cinema" in query.lower() or "movie" in query.lower():
                    result = news_by_category_tool("cinema")
                elif "weather" in query.lower():
                    result = news_by_category_tool("weather")
                elif "tech" in query.lower() or "technology" in query.lower():
                    result = news_by_category_tool("technology")
                elif "sport" in query.lower():
                    result = news_by_category_tool("sports")
                else:
                    result = news_search_tool(query)

            if result["status"] == "success" or result["status"] == "no_results":
                confidence = 0.9 if result["status"] == "success" else 0.6
                return self.format_response(
                    success=result["status"] == "success",
                    data=result,
                    reasoning=f"Found {result.get('count', 0)} relevant articles",
                    confidence=confidence
                )
            else:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning=result.get("message", "News search failed"),
                    confidence=0.5
                )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error searching news: {str(e)}",
                confidence=0.0
            )

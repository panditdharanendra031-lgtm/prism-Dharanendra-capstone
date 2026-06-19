"""
Tavily Real-Time Search Agent - Provides live web search, news, and tracking.
Integrates with Tavily API for real-time information retrieval.
"""

import sys
from pathlib import Path
import json
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse

try:
    from tavily import TavilyClient
    TAVILY_AVAILABLE = True
except ImportError:
    TAVILY_AVAILABLE = False


class TavilyAgent(BaseAgent):
    """
    Real-time search and tracking agent using Tavily API.
    Provides web search, news, and real-time information.
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Tavily Agent.

        Args:
            api_key: Tavily API key (can be set via TAVILY_API_KEY env var)
        """
        super().__init__(
            "TavilyAgent",
            system_prompt=(
                "You are a real-time search and information tracking agent. "
                "Use Tavily API to search for current information, news, trends, "
                "and track real-time data. Provide accurate, timely information "
                "with proper source attribution."
            )
        )

        self.api_key = api_key or self._get_api_key()
        self.client = None

        if self.api_key and TAVILY_AVAILABLE:
            try:
                self.client = TavilyClient(api_key=self.api_key)
            except Exception as e:
                self.logger.warning(f"Failed to initialize Tavily client: {e}")

    def _get_api_key(self) -> Optional[str]:
        """Get Tavily API key from environment."""
        import os
        return os.getenv("TAVILY_API_KEY")

    def execute(self, query: str, **kwargs) -> AgentResponse:
        """
        Execute search query using Tavily.

        Args:
            query: Search query
            **kwargs: Additional arguments (search_type, include_news, etc.)

        Returns:
            AgentResponse with search results
        """
        try:
            if not self.client:
                return self.format_response(
                    success=False,
                    confidence=0.0,
                    reasoning="Tavily client not initialized. Install tavily-python and set TAVILY_API_KEY."
                )

            # Extract search parameters
            search_type = kwargs.get("search_type", "general")
            include_news = kwargs.get("include_news", True)
            include_images = kwargs.get("include_images", False)
            max_results = kwargs.get("max_results", 5)

            self.logger.info(f"[TavilyAgent] Searching: {query} (type: {search_type})")

            # Perform search based on type
            if search_type == "news":
                response = self._search_news(query, max_results)
            elif search_type == "real-time":
                response = self._search_real_time(query, max_results)
            else:
                response = self._search_general(query, max_results, include_images)

            if response:
                return self.format_response(
                    success=True,
                    confidence=0.92,
                    data=response,
                    reasoning=f"Found {len(response.get('results', []))} results for: {query}"
                )
            else:
                return self.format_response(
                    success=False,
                    confidence=0.3,
                    reasoning=f"No results found for query: {query}"
                )

        except Exception as e:
            self.logger.error(f"[TavilyAgent] Error: {str(e)}")
            return self.format_response(
                success=False,
                confidence=0.0,
                reasoning=f"Search failed: {str(e)}"
            )

    def _search_general(self, query: str, max_results: int = 5, include_images: bool = False) -> dict:
        """Perform general web search."""
        try:
            response = self.client.search(
                query=query,
                max_results=max_results,
                include_images=include_images
            )

            return {
                "query": query,
                "search_type": "general",
                "results": response.get("results", []),
                "answer": response.get("answer", ""),
                "total_results": len(response.get("results", [])),
                "response_time_ms": response.get("response_time_ms", 0)
            }
        except Exception as e:
            self.logger.error(f"General search failed: {e}")
            return None

    def _search_news(self, query: str, max_results: int = 5) -> dict:
        """Search for news articles."""
        try:
            response = self.client.search(
                query=query,
                search_type="news",
                max_results=max_results
            )

            if response.get("results"):
                # Format news results
                news_items = []
                for result in response.get("results", []):
                    news_items.append({
                        "title": result.get("title"),
                        "source": result.get("source"),
                        "url": result.get("url"),
                        "published": result.get("published_date", ""),
                        "snippet": result.get("snippet", ""),
                        "image": result.get("image_url", "")
                    })

                return {
                    "query": query,
                    "search_type": "news",
                    "results": news_items,
                    "total_results": len(news_items),
                    "answer": response.get("answer", "")
                }
            return None
        except Exception as e:
            self.logger.error(f"News search failed: {e}")
            return None

    def _search_real_time(self, query: str, max_results: int = 5) -> dict:
        """Search for real-time trending information."""
        try:
            response = self.client.search(
                query=query,
                search_type="real-time",
                max_results=max_results
            )

            return {
                "query": query,
                "search_type": "real-time",
                "results": response.get("results", []),
                "answer": response.get("answer", ""),
                "total_results": len(response.get("results", [])),
                "is_trending": True,
                "response_time_ms": response.get("response_time_ms", 0)
            }
        except Exception as e:
            self.logger.error(f"Real-time search failed: {e}")
            return None

    def search_with_context(self, query: str, context: str = "", **kwargs) -> AgentResponse:
        """
        Search with additional context for better results.

        Args:
            query: Main search query
            context: Additional context for the search
            **kwargs: Additional search parameters

        Returns:
            AgentResponse with enhanced results
        """
        full_query = f"{query} {context}".strip()
        return self.execute(full_query, **kwargs)

    def track_topic(self, topic: str, time_range: str = "1d") -> AgentResponse:
        """
        Track a topic over time.

        Args:
            topic: Topic to track
            time_range: Time range (1d, 1w, 1m, etc.)

        Returns:
            AgentResponse with tracking data
        """
        try:
            response = self.client.search(
                query=topic,
                search_type="news",
                max_results=10
            )

            return self.format_response(
                success=True,
                confidence=0.90,
                data={
                    "topic": topic,
                    "time_range": time_range,
                    "tracking_results": response.get("results", []),
                    "total_articles": len(response.get("results", [])),
                    "trend_status": "trending" if len(response.get("results", [])) > 5 else "moderate"
                },
                reasoning=f"Tracking {len(response.get('results', []))} articles about {topic}"
            )
        except Exception as e:
            self.logger.error(f"Topic tracking failed: {e}")
            return self.format_response(
                success=False,
                confidence=0.0,
                reasoning=f"Failed to track topic: {str(e)}"
            )


def search_web(query: str, api_key: Optional[str] = None, max_results: int = 5) -> dict:
    """
    Convenience function for web search.

    Args:
        query: Search query
        api_key: Tavily API key
        max_results: Maximum results to return

    Returns:
        Search results dictionary
    """
    agent = TavilyAgent(api_key)
    response = agent.execute(query, max_results=max_results)
    return response.data if response.success else {}


def search_news(query: str, api_key: Optional[str] = None, max_results: int = 5) -> dict:
    """
    Convenience function for news search.

    Args:
        query: Search query
        api_key: Tavily API key
        max_results: Maximum results to return

    Returns:
        News results dictionary
    """
    agent = TavilyAgent(api_key)
    response = agent.execute(query, search_type="news", max_results=max_results)
    return response.data if response.success else {}


def search_real_time(query: str, api_key: Optional[str] = None, max_results: int = 5) -> dict:
    """
    Convenience function for real-time search.

    Args:
        query: Search query
        api_key: Tavily API key
        max_results: Maximum results to return

    Returns:
        Real-time results dictionary
    """
    agent = TavilyAgent(api_key)
    response = agent.execute(query, search_type="real-time", max_results=max_results)
    return response.data if response.success else {}

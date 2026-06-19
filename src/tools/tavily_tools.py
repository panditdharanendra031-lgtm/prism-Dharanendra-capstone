"""
Tavily Tools - Real-time search and tracking tools.
Provides functions for web search, news search, and topic tracking.
"""

from typing import Optional, Dict, List
import os


def tavily_search(query: str, search_type: str = "general", max_results: int = 5) -> Dict:
    """
    Perform a Tavily search.

    Args:
        query: Search query string
        search_type: Type of search - 'general', 'news', or 'real-time'
        max_results: Maximum number of results to return

    Returns:
        Dictionary with search results
    """
    try:
        from tavily import TavilyClient

        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            return {
                "status": "error",
                "message": "TAVILY_API_KEY not set. Please set the environment variable.",
                "results": []
            }

        client = TavilyClient(api_key=api_key)

        if search_type == "news":
            response = client.search(
                query=query,
                search_type="news",
                max_results=max_results
            )
        elif search_type == "real-time":
            response = client.search(
                query=query,
                search_type="real-time",
                max_results=max_results
            )
        else:
            response = client.search(
                query=query,
                max_results=max_results
            )

        return {
            "status": "success",
            "query": query,
            "search_type": search_type,
            "results": response.get("results", []),
            "answer": response.get("answer", ""),
            "total_results": len(response.get("results", []))
        }

    except ImportError:
        return {
            "status": "error",
            "message": "tavily-python not installed. Run: pip install tavily-python",
            "results": []
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "results": []
        }


def tavily_search_news(query: str, max_results: int = 5) -> Dict:
    """
    Search for news articles.

    Args:
        query: News search query
        max_results: Maximum articles to return

    Returns:
        Dictionary with news articles
    """
    return tavily_search(query, search_type="news", max_results=max_results)


def tavily_search_real_time(query: str, max_results: int = 5) -> Dict:
    """
    Search for real-time trending information.

    Args:
        query: Real-time search query
        max_results: Maximum results to return

    Returns:
        Dictionary with real-time results
    """
    return tavily_search(query, search_type="real-time", max_results=max_results)


def tavily_track_topic(topic: str) -> Dict:
    """
    Track a topic and get latest information.

    Args:
        topic: Topic to track

    Returns:
        Dictionary with tracking information
    """
    try:
        from tavily import TavilyClient

        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            return {
                "status": "error",
                "message": "TAVILY_API_KEY not set",
                "tracking_data": []
            }

        client = TavilyClient(api_key=api_key)

        # Search for latest on topic
        response = client.search(
            query=topic,
            search_type="news",
            max_results=10
        )

        articles = response.get("results", [])

        return {
            "status": "success",
            "topic": topic,
            "articles": articles,
            "total_articles": len(articles),
            "trend_status": "trending" if len(articles) > 5 else "moderate"
        }

    except ImportError:
        return {
            "status": "error",
            "message": "tavily-python not installed",
            "tracking_data": []
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "tracking_data": []
        }


def tavily_search_with_answer(query: str) -> Dict:
    """
    Perform search and get AI-generated answer.

    Args:
        query: Search query

    Returns:
        Dictionary with search results and AI answer
    """
    try:
        from tavily import TavilyClient

        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            return {
                "status": "error",
                "message": "TAVILY_API_KEY not set",
                "answer": "",
                "sources": []
            }

        client = TavilyClient(api_key=api_key)

        response = client.search(
            query=query,
            max_results=5,
            include_answer=True
        )

        return {
            "status": "success",
            "query": query,
            "answer": response.get("answer", ""),
            "sources": response.get("results", []),
            "total_sources": len(response.get("results", []))
        }

    except ImportError:
        return {
            "status": "error",
            "message": "tavily-python not installed",
            "answer": "",
            "sources": []
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "answer": "",
            "sources": []
        }


# Tool schemas for Claude tool use
TAVILY_SEARCH_SCHEMA = {
    "name": "tavily_search",
    "description": "Search the web using Tavily API for real-time information",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query string"
            },
            "search_type": {
                "type": "string",
                "enum": ["general", "news", "real-time"],
                "description": "Type of search to perform"
            },
            "max_results": {
                "type": "integer",
                "description": "Maximum number of results to return (1-10)"
            }
        },
        "required": ["query"]
    }
}

TAVILY_NEWS_SEARCH_SCHEMA = {
    "name": "tavily_news_search",
    "description": "Search for news articles using Tavily API",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "News search query"
            },
            "max_results": {
                "type": "integer",
                "description": "Maximum number of articles to return"
            }
        },
        "required": ["query"]
    }
}

TAVILY_REAL_TIME_SCHEMA = {
    "name": "tavily_real_time_search",
    "description": "Search for real-time trending information using Tavily API",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Real-time search query"
            },
            "max_results": {
                "type": "integer",
                "description": "Maximum number of results to return"
            }
        },
        "required": ["query"]
    }
}

TAVILY_TRACK_TOPIC_SCHEMA = {
    "name": "tavily_track_topic",
    "description": "Track a topic and get latest information",
    "input_schema": {
        "type": "object",
        "properties": {
            "topic": {
                "type": "string",
                "description": "Topic to track"
            }
        },
        "required": ["topic"]
    }
}

TAVILY_ANSWER_SCHEMA = {
    "name": "tavily_search_with_answer",
    "description": "Search the web and get an AI-generated answer",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query for which to get an AI answer"
            }
        },
        "required": ["query"]
    }
}

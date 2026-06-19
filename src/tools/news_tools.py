"""News tools for fetching and searching news articles."""
from typing import Optional, List


def news_search_tool(query: str, category: str = "") -> dict:
    """
    Search for news articles by query and optional category.
    Mock implementation - returns simulated news data.

    Args:
        query: Search query or topic
        category: Optional category (e.g., Cinema, Technology, Sports)

    Returns:
        Dictionary with news articles
    """
    # Mock news database
    mock_news = {
        "cinema": [
            {
                "title": "New Bollywood Film Released",
                "source": "Entertainment Weekly",
                "date": "2024-06-15",
                "description": "Latest blockbuster movie hits theaters across India"
            },
            {
                "title": "Oscar Winners Announced",
                "source": "Film Daily",
                "date": "2024-06-10",
                "description": "Academy Awards ceremony celebrated world cinema"
            }
        ],
        "technology": [
            {
                "title": "AI Advances in 2024",
                "source": "Tech Crunch",
                "date": "2024-06-18",
                "description": "Recent breakthroughs in artificial intelligence"
            },
            {
                "title": "Cloud Computing Trends",
                "source": "InfoQ",
                "date": "2024-06-12",
                "description": "Enterprise cloud adoption continues to grow"
            }
        ],
        "sports": [
            {
                "title": "Cricket World Cup Updates",
                "source": "ESPN Sports",
                "date": "2024-06-17",
                "description": "Latest matches and standings"
            },
            {
                "title": "Tennis Grand Slam Season",
                "source": "Sports Network",
                "date": "2024-06-14",
                "description": "Top players compete in major tournaments"
            }
        ],
        "weather": [
            {
                "title": "Monsoon Season Forecasts",
                "source": "Weather News",
                "date": "2024-06-18",
                "description": "Heavy rains expected in India"
            },
            {
                "title": "Climate Change Impact",
                "source": "Climate Daily",
                "date": "2024-06-16",
                "description": "Global weather patterns shifting"
            }
        ]
    }

    # Search in mock news
    results = []
    search_lower = query.lower()
    category_lower = category.lower()

    # First, filter by category if provided
    if category_lower:
        articles = mock_news.get(category_lower, [])
    else:
        # Search across all categories
        articles = []
        for cat_articles in mock_news.values():
            articles.extend(cat_articles)

    # Then filter by search query
    for article in articles:
        if (search_lower in article["title"].lower() or
            search_lower in article["description"].lower()):
            results.append(article)

    # If no exact match, return all from category
    if not results and category_lower:
        results = mock_news.get(category_lower, [])

    return {
        "status": "success" if results else "no_results",
        "query": query,
        "category": category,
        "count": len(results),
        "articles": results
    }


def news_by_category_tool(category: str) -> dict:
    """
    Get news articles by category.

    Args:
        category: News category (cinema, technology, sports, weather, etc.)

    Returns:
        Dictionary with news articles
    """
    categories = {
        "cinema": "Cinema & Entertainment",
        "technology": "Technology & Innovation",
        "sports": "Sports & Athletics",
        "weather": "Weather & Climate"
    }

    category_lower = category.lower()
    if category_lower in categories:
        return news_search_tool("", category)

    return {
        "status": "invalid_category",
        "available_categories": list(categories.keys()),
        "message": f"Category '{category}' not found"
    }


# Tool definitions for Claude tool use
NEWS_SEARCH_SCHEMA = {
    "name": "news_search",
    "description": "Search for news articles by query and optional category",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search query or keywords"
            },
            "category": {
                "type": "string",
                "description": "Optional category filter (cinema, technology, sports, weather)"
            }
        },
        "required": ["query"]
    }
}

NEWS_BY_CATEGORY_SCHEMA = {
    "name": "news_by_category",
    "description": "Get news articles by specific category",
    "input_schema": {
        "type": "object",
        "properties": {
            "category": {
                "type": "string",
                "description": "News category (cinema, technology, sports, weather)"
            }
        },
        "required": ["category"]
    }
}

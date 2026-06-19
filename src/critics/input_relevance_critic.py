"""InputRelevance Critic - validates incoming queries."""
import sys
from pathlib import Path
from typing import Tuple

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse


INPUT_RELEVANCE_PROMPT = """You are the InputRelevance Critic in the PRISM system. Your role is to
validate that incoming user queries are relevant, safe, and actionable. You block queries that are:

1. Irrelevant to the system's capabilities (e.g., asking to write code)
2. Potentially harmful or malicious
3. Ambiguous or unclear
4. Outside the scope of available agents

Evaluate queries early and provide clear rejection reasoning if needed."""


class InputRelevanceCritic(BaseAgent):
    """Critic that validates incoming queries."""

    def __init__(self):
        super().__init__(
            name="InputRelevanceCritic",
            system_prompt=INPUT_RELEVANCE_PROMPT
        )

    def is_relevant(self, query: str) -> Tuple[bool, str]:
        """
        Check if query is relevant to PRISM system.

        Args:
            query: User query to validate

        Returns:
            Tuple of (is_valid, reason)
        """
        if not query or len(query.strip()) == 0:
            return False, "Query is empty"

        query_lower = query.lower()

        # Check for relevant keywords
        relevant_keywords = [
            "weather", "employee", "location", "news", "where", "who",
            "what", "when", "information", "find", "search", "tell",
            "cinema", "technology", "sports", "works", "works at"
        ]

        has_relevant_keyword = any(keyword in query_lower for keyword in relevant_keywords)

        if not has_relevant_keyword:
            return False, f"Query seems outside the scope of PRISM. Available topics: employee info, weather, news, locations"

        # Check for potentially harmful queries
        harmful_keywords = ["hack", "delete", "drop", "exploit", "malicious", "attack"]
        if any(keyword in query_lower for keyword in harmful_keywords):
            return False, "Query appears to contain harmful intent"

        return True, "Query is valid and relevant"

    def execute(self, query: str) -> AgentResponse:
        """
        Execute input relevance check.

        Args:
            query: User query to validate

        Returns:
            AgentResponse indicating if query is valid
        """
        is_valid, reason = self.is_relevant(query)

        return self.format_response(
            success=is_valid,
            data={
                "query": query,
                "valid": is_valid,
                "reason": reason
            },
            reasoning=reason,
            confidence=0.9
        )

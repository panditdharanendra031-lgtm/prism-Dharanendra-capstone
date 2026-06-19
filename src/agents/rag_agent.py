"""RAG Agent - semantic search over documents."""
import sys
from pathlib import Path
from typing import Optional, List

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse


RAG_AGENT_PROMPT = """You are the RAG (Retrieval-Augmented Generation) Agent in the PRISM system.
Your role is to perform semantic searches over a document corpus to retrieve relevant information.

You maintain an embeddings database and can search for related documents based on semantic similarity.
When asked to search for information, retrieve relevant documents and provide context."""


class RAGAgent(BaseAgent):
    """Agent for semantic search and retrieval-augmented generation."""

    def __init__(self):
        super().__init__(
            name="RAGAgent",
            system_prompt=RAG_AGENT_PROMPT
        )
        # Mock document corpus
        self.documents = [
            {
                "id": 1,
                "title": "Employee Benefits Policy",
                "content": "All employees are entitled to health insurance, retirement plans, and paid time off",
                "category": "HR"
            },
            {
                "id": 2,
                "title": "Remote Work Guidelines",
                "content": "Employees can work remotely up to 3 days per week with manager approval",
                "category": "HR"
            },
            {
                "id": 3,
                "title": "Safety Protocols",
                "content": "All office locations have emergency exits, first aid kits, and safety briefings",
                "category": "Safety"
            },
            {
                "id": 4,
                "title": "IT Security Standards",
                "content": "All employees must use VPN, enable 2FA, and follow security policies",
                "category": "IT"
            }
        ]

    def semantic_search(self, query: str, top_k: int = 3) -> List[dict]:
        """
        Perform simple keyword-based search (mock semantic search).

        Args:
            query: Search query
            top_k: Number of top results to return

        Returns:
            List of relevant documents
        """
        query_lower = query.lower()
        results = []

        for doc in self.documents:
            # Simple keyword matching (mock semantic similarity)
            score = 0
            if query_lower in doc["content"].lower():
                score += 2
            if query_lower in doc["title"].lower():
                score += 1

            if score > 0:
                results.append({
                    **doc,
                    "score": score
                })

        # Sort by score and return top_k
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top_k]

    def execute(self, query: str, search_query: Optional[str] = None) -> AgentResponse:
        """
        Execute semantic search over documents.

        Args:
            query: The user's query
            search_query: Optional search keywords

        Returns:
            AgentResponse with relevant documents
        """
        try:
            search_text = search_query or query

            # Perform semantic search
            results = self.semantic_search(search_text)

            if results:
                return self.format_response(
                    success=True,
                    data={
                        "query": search_text,
                        "results_count": len(results),
                        "documents": results
                    },
                    reasoning=f"Found {len(results)} relevant documents",
                    confidence=0.85
                )
            else:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning="No relevant documents found for query",
                    confidence=0.5
                )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error performing semantic search: {str(e)}",
                confidence=0.0
            )

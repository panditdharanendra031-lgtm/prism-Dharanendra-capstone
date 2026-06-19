"""Base agent class with common functionality."""
from typing import Optional, Any, Dict
from pydantic import BaseModel, Field
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from config import MODEL_ID, TEMPERATURE, MAX_TOKENS


class AgentResponse(BaseModel):
    """Standard response format for all agents."""
    agent_name: str
    success: bool
    data: Any
    reasoning: Optional[str] = None
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    raw_response: Optional[str] = None


class BaseAgent:
    """Base class for PRISM agents."""

    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.model_id = MODEL_ID
        self.temperature = TEMPERATURE
        self.max_tokens = MAX_TOKENS

    def format_response(
        self,
        success: bool,
        data: Any,
        reasoning: Optional[str] = None,
        confidence: float = 1.0,
        raw_response: Optional[str] = None
    ) -> AgentResponse:
        """Format agent response using standard schema."""
        return AgentResponse(
            agent_name=self.name,
            success=success,
            data=data,
            reasoning=reasoning,
            confidence=confidence,
            raw_response=raw_response
        )

    def execute(self, **kwargs) -> AgentResponse:
        """Execute agent logic. Override in subclasses."""
        raise NotImplementedError("Subclasses must implement execute()")


class MockAgentClient:
    """Mock Anthropic client for testing without API calls."""

    def __init__(self):
        self.model_id = MODEL_ID
        self.temperature = TEMPERATURE
        self.max_tokens = MAX_TOKENS

    def messages_create(self, model: str, system: str, messages: list, tools: list = None, **kwargs) -> Any:
        """Mock message creation."""
        # This is a mock implementation
        # In real implementation, would call Anthropic API
        return {
            "content": [{"text": "Mock response", "type": "text"}],
            "stop_reason": "end_turn"
        }

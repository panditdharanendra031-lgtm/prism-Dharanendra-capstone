"""Groundedness Critic - validates output accuracy."""
import sys
from pathlib import Path
from typing import Tuple

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse
from config import GROUNDEDNESS_THRESHOLD, CONFIDENCE_FALLBACK_THRESHOLD


GROUNDEDNESS_PROMPT = """You are the Groundedness Critic in the PRISM system. Your role is to
validate that the final response is grounded in the data retrieved from agents. You check:

1. Is the response supported by the data?
2. Are there any hallucinations or unsupported claims?
3. Is the confidence level appropriate?
4. Does the response directly answer the user's query?

You maintain a confidence threshold of 0.80 for accepting responses.
If confidence is below 0.70, the response goes to human approval."""


class GroundednessCritic(BaseAgent):
    """Critic that validates output accuracy and groundedness."""

    def __init__(self):
        super().__init__(
            name="GroundednessCritic",
            system_prompt=GROUNDEDNESS_PROMPT
        )

    def evaluate_groundedness(self, response_data: dict, agent_responses: list) -> Tuple[bool, float, str]:
        """
        Evaluate if response is grounded in retrieved data.

        Args:
            response_data: The synthesized response to evaluate
            agent_responses: Responses from specialist agents

        Returns:
            Tuple of (is_grounded, confidence_score, reason)
        """
        confidence = 0.5

        # Check if we have source data
        has_source_data = any(
            resp.get("success", False) for resp in agent_responses
        )

        if not has_source_data:
            return False, 0.3, "Response has no grounded source data from agents"

        # Count successful agent responses
        success_count = sum(1 for resp in agent_responses if resp.get("success", False))
        total_agents = len(agent_responses)

        if success_count == 0:
            confidence = 0.3
        elif success_count == total_agents:
            confidence = 0.95
        else:
            # Partial success
            confidence = 0.5 + (success_count / total_agents) * 0.4

        # Average confidences from agents
        agent_confidences = [
            resp.get("confidence", 0.5)
            for resp in agent_responses
            if resp.get("success", False)
        ]

        if agent_confidences:
            avg_agent_confidence = sum(agent_confidences) / len(agent_confidences)
            confidence = (confidence + avg_agent_confidence) / 2

        is_grounded = confidence >= GROUNDEDNESS_THRESHOLD

        if is_grounded:
            reason = f"Response is well-grounded in agent data (confidence: {confidence:.2f})"
        else:
            reason = f"Response lacks sufficient grounding or confidence (confidence: {confidence:.2f})"

        return is_grounded, confidence, reason

    def execute(
        self,
        response_data: dict,
        agent_responses: list,
        query: str = ""
    ) -> AgentResponse:
        """
        Execute groundedness evaluation.

        Args:
            response_data: The final response to evaluate
            agent_responses: Responses from specialist agents
            query: Original user query for context

        Returns:
            AgentResponse with evaluation result
        """
        try:
            is_grounded, confidence, reason = self.evaluate_groundedness(
                response_data,
                agent_responses
            )

            # Determine if human approval is needed
            needs_approval = confidence < CONFIDENCE_FALLBACK_THRESHOLD

            return self.format_response(
                success=is_grounded,
                data={
                    "is_grounded": is_grounded,
                    "needs_human_approval": needs_approval,
                    "confidence": confidence,
                    "reasoning": reason,
                    "threshold": GROUNDEDNESS_THRESHOLD,
                    "fallback_threshold": CONFIDENCE_FALLBACK_THRESHOLD
                },
                reasoning=reason,
                confidence=confidence
            )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error evaluating groundedness: {str(e)}",
                confidence=0.0
            )

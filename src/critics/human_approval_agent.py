"""Human Approval Agent - HTI fallback for ambiguous responses."""
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse


HUMAN_APPROVAL_PROMPT = """You are the Human Approval Agent in the PRISM system. Your role is to
trigger human-in-the-loop (HTI) review when system confidence is low. You present the response
to a human reviewer and collect their approval verdict.

When triggered, you:
1. Present the original query
2. Show the system's proposed response
3. Request human approval or rejection
4. Collect human feedback if available"""


class HumanApprovalAgent(BaseAgent):
    """Agent that handles human-in-the-loop approval."""

    def __init__(self):
        super().__init__(
            name="HumanApprovalAgent",
            system_prompt=HUMAN_APPROVAL_PROMPT
        )

    def request_approval(
        self,
        query: str,
        proposed_response: dict,
        reason: str,
        confidence: float
    ) -> tuple:
        """
        Request human approval for a response.

        Args:
            query: Original user query
            proposed_response: The response to approve
            reason: Reason why human approval is needed
            confidence: System confidence score

        Returns:
            Tuple of (approved, feedback)
        """
        print("\n" + "="*80)
        print("HUMAN APPROVAL REQUIRED")
        print("="*80)
        print(f"\nOriginal Query: {query}")
        print(f"System Confidence: {confidence:.2f}")
        print(f"Reason for Review: {reason}")
        print(f"\nProposed Response:")
        print(f"  {proposed_response}")
        print("\n" + "-"*80)

        while True:
            approval = input("\nDo you approve this response? (yes/no/skip): ").lower().strip()

            if approval in ["yes", "y", "approve"]:
                feedback = input("Additional feedback (optional): ").strip()
                return True, feedback or "Approved by human reviewer"

            elif approval in ["no", "n", "reject"]:
                feedback = input("Rejection reason: ").strip()
                return False, feedback or "Rejected by human reviewer"

            elif approval in ["skip", "s"]:
                return None, "Skipped by user"

            else:
                print("Please enter 'yes', 'no', or 'skip'")

    def execute(
        self,
        query: str,
        proposed_response: dict,
        reason: str = "",
        confidence: float = 0.0,
        auto_approve: bool = False
    ) -> AgentResponse:
        """
        Execute human approval workflow.

        Args:
            query: Original user query
            proposed_response: Response to approve
            reason: Reason for human review
            confidence: System confidence score
            auto_approve: If True, auto-approve without prompting

        Returns:
            AgentResponse with approval result
        """
        try:
            if auto_approve:
                # For testing/automation, auto-approve
                approved = True
                feedback = "Auto-approved for testing"
            else:
                # Request human approval
                approved, feedback = self.request_approval(
                    query,
                    proposed_response,
                    reason,
                    confidence
                )

            if approved is None:
                return self.format_response(
                    success=False,
                    data={
                        "approved": None,
                        "feedback": feedback,
                        "skipped": True
                    },
                    reasoning="User skipped approval",
                    confidence=0.0
                )

            return self.format_response(
                success=approved,
                data={
                    "approved": approved,
                    "feedback": feedback,
                    "original_confidence": confidence
                },
                reasoning=f"Human review: {'approved' if approved else 'rejected'}",
                confidence=0.9 if approved else 0.5
            )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error in human approval workflow: {str(e)}",
                confidence=0.0
            )

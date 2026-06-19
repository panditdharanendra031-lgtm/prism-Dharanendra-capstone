"""Employee Agent - queries employee database."""
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.base_agent import BaseAgent, AgentResponse
from tools.db_tools import employee_lookup_tool, get_gender_statistics_tool


EMPLOYEE_AGENT_PROMPT = """You are the Employee Agent in the PRISM system. Your role is to query
the HR database to retrieve employee information. You have access to an employee database with
information about employees including their name, department, location, manager, contact details.

When asked to find an employee, use the employee_lookup tool to search the database.
Always provide the user with accurate information and note if an employee is not found."""


class EmployeeAgent(BaseAgent):
    """Agent for querying employee information."""

    def __init__(self):
        super().__init__(
            name="EmployeeAgent",
            system_prompt=EMPLOYEE_AGENT_PROMPT
        )

    def execute(self, query: str, employee_name: Optional[str] = None) -> AgentResponse:
        """
        Execute employee lookup or statistics query.

        Args:
            query: The user's query
            employee_name: Optional employee name to lookup

        Returns:
            AgentResponse with employee information or statistics
        """
        try:
            query_lower = query.lower()

            # Check for statistics/aggregation queries
            if any(keyword in query_lower for keyword in ["total", "male", "female", "gender", "count", "how many"]):
                result = get_gender_statistics_tool()
                if result["status"] == "success":
                    stats = result["statistics"]
                    total = result["total_employees"]
                    return self.format_response(
                        success=True,
                        data=result,
                        reasoning=f"Retrieved gender statistics for {total} employees",
                        confidence=0.95
                    )

            if not employee_name:
                # Extract employee name from query (improved extraction)
                # Common patterns: "where X works", "who is X", "tell me about X"

                # List of known employees for better extraction
                known_employees = ["raghav", "priya", "john", "sarah", "emma", "hiroshi"]

                # Try to find known employees in query
                for emp in known_employees:
                    if emp in query_lower:
                        employee_name = emp
                        break

                # If not found, try pattern extraction
                if not employee_name:
                    patterns = [
                        (r"where (.+?) works", 1),
                        (r"about (.+?)?[?.]", 1),
                        (r"find (.+?)[?.]", 1),
                    ]
                    for pattern, group in patterns:
                        import re
                        match = re.search(pattern, query_lower)
                        if match:
                            employee_name = match.group(group).strip()
                            break

            if not employee_name:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning="Could not extract employee name from query"
                )

            # Use database tool to lookup employee
            result = employee_lookup_tool(employee_name)

            if result["status"] == "success":
                return self.format_response(
                    success=True,
                    data=result["data"],
                    reasoning=f"Successfully found employee {result['data']['name']}",
                    confidence=0.95
                )
            else:
                return self.format_response(
                    success=False,
                    data=None,
                    reasoning=result.get("message", "Employee not found"),
                    confidence=0.5
                )

        except Exception as e:
            return self.format_response(
                success=False,
                data=None,
                reasoning=f"Error querying employee database: {str(e)}",
                confidence=0.0
            )

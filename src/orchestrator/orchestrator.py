"""Prism Conductor - Multi-agent orchestrator using manager pattern."""
import sys
from pathlib import Path
from typing import Dict, Optional, Any
import json

sys.path.insert(0, str(Path(__file__).parent.parent))

from critics.input_relevance_critic import InputRelevanceCritic
from critics.groundedness_critic import GroundednessCritic
from critics.human_approval_agent import HumanApprovalAgent
from agents.employee_agent import EmployeeAgent
from agents.location_agent import LocationAgent
from agents.weather_agent import WeatherAgent
from agents.news_agent import NewsAgent
from agents.rag_agent import RAGAgent
from agents.tavily_agent import TavilyAgent
from synthesis.synthesis_agent import SynthesisAgent
from config import GROUNDEDNESS_THRESHOLD, CONFIDENCE_FALLBACK_THRESHOLD


class PrismConductor:
    """
    Manager-pattern orchestrator for PRISM multi-agent system.
    Routes queries to appropriate agents and manages execution flow.
    """

    def __init__(self, enable_human_approval: bool = False):
        """
        Initialize PRISM Conductor.

        Args:
            enable_human_approval: Enable human-in-the-loop approval
        """
        # Initialize critics
        self.input_critic = InputRelevanceCritic()
        self.groundedness_critic = GroundednessCritic()
        self.human_approval_agent = HumanApprovalAgent()

        # Initialize specialist agents
        self.employee_agent = EmployeeAgent()
        self.location_agent = LocationAgent()
        self.weather_agent = WeatherAgent()
        self.news_agent = NewsAgent()
        self.rag_agent = RAGAgent()
        self.tavily_agent = TavilyAgent()

        # Initialize synthesis agent
        self.synthesis_agent = SynthesisAgent()

        self.enable_human_approval = enable_human_approval
        self.execution_log = []

    def analyze_query(self, query: str) -> Dict[str, Any]:
        """
        Analyze query to determine which agents to activate.

        Args:
            query: User query

        Returns:
            Dictionary with query analysis and agent routing
        """
        query_lower = query.lower()
        agents_to_activate = []

        # Routing logic
        if any(word in query_lower for word in ["weather", "temperature", "condition", "rain", "sunny"]):
            agents_to_activate.append("weather")

        if any(word in query_lower for word in ["employee", "who", "works", "name", "manager", "department"]):
            agents_to_activate.append("employee")

        if any(word in query_lower for word in ["location", "where", "city", "region", "located"]):
            agents_to_activate.append("location")

        if any(word in query_lower for word in ["news", "article", "cinema", "movie", "tech", "sport"]):
            agents_to_activate.append("news")

        if any(word in query_lower for word in ["information", "policy", "benefit", "guideline", "standard"]):
            agents_to_activate.append("rag")

        if any(word in query_lower for word in ["search", "find", "latest", "trending", "real-time", "current", "tracking", "web"]):
            agents_to_activate.append("tavily")

        # If weather mentioned with employee/location, enable location too
        if "weather" in agents_to_activate:
            if "employee" in agents_to_activate and "location" not in agents_to_activate:
                agents_to_activate.append("location")

        return {
            "query": query,
            "agents_to_activate": agents_to_activate,
            "complexity": len(agents_to_activate)
        }

    def execute_agents(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute appropriate agents based on query analysis.

        Args:
            analysis: Query analysis from analyze_query

        Returns:
            Dictionary with agent execution results
        """
        results = {}
        query = analysis["query"]
        agents_to_activate = analysis["agents_to_activate"]

        # Ensure proper execution order: employee -> location -> weather
        # This prevents weather from running before location resolves coordinates
        execution_order = []

        # Add dependent agents first
        if "employee" in agents_to_activate:
            execution_order.append("employee")
        if "location" in agents_to_activate:
            execution_order.append("location")
        if "weather" in agents_to_activate:
            execution_order.append("weather")

        # Add independent agents
        for agent in agents_to_activate:
            if agent not in execution_order:
                execution_order.append(agent)

        for agent_name in execution_order:
            try:
                if agent_name == "employee":
                    result = self.employee_agent.execute(query)
                    results["employee"] = result.model_dump() if hasattr(result, "model_dump") else result.__dict__

                    # Debug: Log employee result
                    emp_result = results["employee"]
                    if emp_result.get("success"):
                        emp_data = emp_result.get("data", {})
                        print(f"[DEBUG] Employee found: {emp_data.get('name')}, Location: {emp_data.get('location')}")

                elif agent_name == "location":
                    # If we have employee data, extract location from it
                    location_name = None
                    if "employee" in results:
                        emp_result = results["employee"]
                        if isinstance(emp_result, dict) and emp_result.get("success"):
                            emp_data = emp_result.get("data", {})
                            location_name = emp_data.get("location")

                    # Debug: Log location extraction
                    print(f"[DEBUG] Executing LocationAgent with location_name={location_name}")

                    result = self.location_agent.execute(query, location_name=location_name)
                    results["location"] = result.model_dump() if hasattr(result, "model_dump") else result.__dict__

                    # Debug: Log location result
                    loc_result = results["location"]
                    if loc_result.get("success"):
                        loc_data = loc_result.get("data", {})
                        print(f"[DEBUG] Location resolved: {loc_data.get('location')}, Lat: {loc_data.get('latitude')}, Lon: {loc_data.get('longitude')}")

                elif agent_name == "weather":
                    # If we have location data, use it
                    location_data = None
                    if "location" in results:
                        loc_result = results["location"]
                        if isinstance(loc_result, dict) and loc_result.get("success"):
                            location_data = loc_result.get("data", {})

                    # Debug: Log weather input
                    if location_data:
                        latitude = location_data.get("latitude")
                        longitude = location_data.get("longitude")
                        location_name = location_data.get("location")
                        print(f"[DEBUG] Executing WeatherAgent with location_name={location_name}, lat={latitude}, lon={longitude}")

                        # Only call if we have valid coordinates
                        if latitude is not None and longitude is not None:
                            result = self.weather_agent.execute(
                                query,
                                location_name=location_name,
                                latitude=latitude,
                                longitude=longitude
                            )
                        else:
                            print(f"[DEBUG] Missing coordinates, calling weather agent without them")
                            result = self.weather_agent.execute(query)
                    else:
                        print(f"[DEBUG] No location data available, calling weather agent with just query")
                        result = self.weather_agent.execute(query)

                    results["weather"] = result.model_dump() if hasattr(result, "model_dump") else result.__dict__

                elif agent_name == "news":
                    result = self.news_agent.execute(query)
                    results["news"] = result.model_dump() if hasattr(result, "model_dump") else result.__dict__

                elif agent_name == "rag":
                    result = self.rag_agent.execute(query)
                    results["rag"] = result.model_dump() if hasattr(result, "model_dump") else result.__dict__

                elif agent_name == "tavily":
                    result = self.tavily_agent.execute(query)
                    results["tavily"] = result.model_dump() if hasattr(result, "model_dump") else result.__dict__

            except Exception as e:
                results[agent_name] = {
                    "agent_name": agent_name,
                    "success": False,
                    "data": None,
                    "reasoning": f"Error executing agent: {str(e)}",
                    "confidence": 0.0
                }

        return results

    def orchestrate(self, query: str, auto_approve: bool = False) -> Dict[str, Any]:
        """
        Main orchestration flow: validation -> routing -> execution -> synthesis -> validation.

        Args:
            query: User query
            auto_approve: Auto-approve without human intervention

        Returns:
            Final response from PRISM system
        """
        self.execution_log = []

        # Step 1: Input Relevance Check
        print("\n[PRISM Conductor] Starting orchestration...")
        print(f"[PRISM Conductor] Received query: {query}\n")

        input_check = self.input_critic.execute(query)
        input_result = input_check.model_dump() if hasattr(input_check, "model_dump") else input_check.__dict__
        self.execution_log.append(("InputRelevanceCritic", input_result))

        if not input_result.get("success"):
            print(f"[InputRelevanceCritic] [FAIL] Query rejected: {input_result.get('reasoning')}\n")
            return {
                "status": "rejected",
                "reason": input_result.get("reasoning"),
                "execution_log": self.execution_log
            }

        print("[InputRelevanceCritic] [VALID] Query validated\n")

        # Step 2: Query Analysis & Routing
        print("[PrismConductor] Analyzing query and routing to agents...")
        analysis = self.analyze_query(query)
        print(f"[PrismConductor] Agents to activate: {analysis['agents_to_activate']}\n")

        # Step 3: Execute Specialist Agents
        print("[PrismConductor] Executing specialist agents...")
        agent_results = self.execute_agents(analysis)

        for agent_name, result in agent_results.items():
            status = "[OK]" if result.get("success") else "[FAIL]"
            print(f"[{agent_name}] {status} Confidence: {result.get('confidence', 0):.2f}")
            self.execution_log.append((agent_name, result))

        print()

        # Step 4: Synthesis
        print("[SynthesisAgent] Synthesizing results...")
        synthesis_result = self.synthesis_agent.execute(query, agent_results)
        synthesis_data = synthesis_result.model_dump() if hasattr(synthesis_result, "model_dump") else synthesis_result.__dict__
        self.execution_log.append(("SynthesisAgent", synthesis_data))

        if not synthesis_data.get("success"):
            print(f"[SynthesisAgent] [FAIL] Synthesis failed\n")
            return {
                "status": "synthesis_failed",
                "reason": synthesis_data.get("reasoning"),
                "execution_log": self.execution_log
            }

        print(f"[SynthesisAgent] [OK] Response synthesized\n")

        # Step 5: Groundedness Check
        print("[GroundednessCritic] Evaluating groundedness and confidence...")
        agent_responses = list(agent_results.values())
        groundedness_result = self.groundedness_critic.execute(
            synthesis_data.get("data", {}),
            agent_responses,
            query
        )
        groundedness_data = groundedness_result.model_dump() if hasattr(groundedness_result, "model_dump") else groundedness_result.__dict__
        self.execution_log.append(("GroundednessCritic", groundedness_data))

        confidence = groundedness_data.get("data", {}).get("confidence", 0)
        needs_approval = groundedness_data.get("data", {}).get("needs_human_approval", False)

        print(f"[GroundednessCritic] Confidence: {confidence:.2f}")
        print(f"[GroundednessCritic] Needs human approval: {needs_approval}\n")

        # Step 6: Human Approval (if needed)
        if needs_approval and self.enable_human_approval:
            print("[HumanApprovalAgent] Requesting human approval...\n")
            approval_result = self.human_approval_agent.execute(
                query,
                synthesis_data.get("data", {}).get("synthesized_response", ""),
                f"Confidence below threshold ({confidence:.2f} < {CONFIDENCE_FALLBACK_THRESHOLD})",
                confidence,
                auto_approve=auto_approve
            )
            approval_data = approval_result.model_dump() if hasattr(approval_result, "model_dump") else approval_result.__dict__
            self.execution_log.append(("HumanApprovalAgent", approval_data))

            if not approval_data.get("success"):
                print(f"\n[HumanApprovalAgent] [FAIL] Response rejected by human\n")
                return {
                    "status": "rejected_by_human",
                    "reason": approval_data.get("data", {}).get("feedback"),
                    "execution_log": self.execution_log
                }

            print(f"\n[HumanApprovalAgent] [OK] Response approved by human\n")

        # Step 7: Return Final Response
        print("="*80)
        print("FINAL RESPONSE")
        print("="*80)
        print(f"\n{synthesis_data.get('data', {}).get('synthesized_response', 'No response')}\n")

        return {
            "status": "success",
            "query": query,
            "response": synthesis_data.get("data", {}).get("synthesized_response"),
            "confidence": confidence,
            "execution_log": self.execution_log
        }

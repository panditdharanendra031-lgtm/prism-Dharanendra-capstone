#!/usr/bin/env python3
"""
PRISM CLI - Main entry point for the Polyglot Retrieval Intelligence
for Structured & Mixed-source Information system.
"""

import sys
import argparse
from pathlib import Path
import json

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from database import init_db
from orchestrator.orchestrator import PrismConductor
from config import DB_PATH


def init_database():
    """Initialize the database if not exists."""
    if not DB_PATH.exists():
        print("[Main] Initializing database...")
        init_db()
        print(f"[Main] Database initialized at {DB_PATH}\n")


def interactive_mode(conductor: PrismConductor):
    """Run PRISM in interactive mode."""
    print("\n" + "="*80)
    print("PRISM - Polyglot Retrieval Intelligence for Structured & Mixed-source Info")
    print("="*80)
    print("\nWelcome! Enter your queries to retrieve information.")
    print("Examples:")
    print("  - 'What is the weather where Raghav works?'")
    print("  - 'Tell me about Priya Sharma'")
    print("  - 'What news is there about cinema?'")
    print("  - 'Type 'exit' or 'quit' to end session\n")

    while True:
        try:
            query = input("\nYou: ").strip()

            if query.lower() in ["exit", "quit", "q"]:
                print("\nGoodbye!")
                break

            if not query:
                print("Please enter a query.")
                continue

            # Execute orchestration
            result = conductor.orchestrate(query, auto_approve=True)

            # Print result summary
            if result.get("status") == "success":
                print(f"\nResponse generated with {result.get('confidence', 0):.2f}% confidence")
            else:
                print(f"\nQuery failed: {result.get('reason')}")

        except KeyboardInterrupt:
            print("\n\nSession interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.\n")


def demo_mode(conductor: PrismConductor):
    """Run predefined demo scenarios."""
    demo_queries = [
        "What's the weather where Raghav works?",
        "Tell me about Priya Sharma",
        "What's the weather in San Francisco?",
        "What news is there about cinema?",
        "What are the remote work guidelines?"
    ]

    print("\n" + "="*80)
    print("PRISM DEMO - Running Sample Scenarios")
    print("="*80 + "\n")

    for i, query in enumerate(demo_queries, 1):
        print(f"\n{'='*80}")
        print(f"SCENARIO {i}")
        print(f"{'='*80}")
        print(f"Query: {query}\n")

        result = conductor.orchestrate(query, auto_approve=True)

        # Save result to file
        output_file = Path(__file__).parent.parent / "outputs" / f"scenario_{i}.json"
        output_file.parent.mkdir(exist_ok=True)

        with open(output_file, "w") as f:
            json.dump(result, f, indent=2, default=str)

        print(f"\n[Main] Output saved to: {output_file}")


def single_query_mode(query: str, conductor: PrismConductor):
    """Run a single query and print results."""
    print(f"\nQuery: {query}\n")

    result = conductor.orchestrate(query, auto_approve=True)

    # Print detailed execution log
    print("\n" + "="*80)
    print("EXECUTION LOG")
    print("="*80)

    for agent_name, agent_result in result.get("execution_log", []):
        print(f"\n[{agent_name}]")
        if isinstance(agent_result, dict):
            print(f"  Success: {agent_result.get('success')}")
            print(f"  Confidence: {agent_result.get('confidence', 0):.2f}")
            if agent_result.get("reasoning"):
                print(f"  Reasoning: {agent_result.get('reasoning')}")

    # Save result
    output_file = Path(__file__).parent.parent / "outputs" / "single_query_result.json"
    output_file.parent.mkdir(exist_ok=True)

    with open(output_file, "w") as f:
        json.dump(result, f, indent=2, default=str)

    print(f"\n[Main] Result saved to: {output_file}")


def main():
    """Main CLI handler."""
    parser = argparse.ArgumentParser(
        description="PRISM - Polyglot Retrieval Intelligence for Structured & Mixed-source Information",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --interactive
  python main.py --query "What's the weather where Raghav works?"
  python main.py --demo
        """
    )

    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Run in interactive mode (default)"
    )
    parser.add_argument(
        "--query",
        type=str,
        help="Execute a single query"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run demo scenarios"
    )
    parser.add_argument(
        "--no-approval",
        action="store_true",
        help="Disable human approval prompts"
    )

    args = parser.parse_args()

    # Initialize database
    init_database()

    # Create conductor
    conductor = PrismConductor(enable_human_approval=True)

    # Run appropriate mode
    if args.query:
        single_query_mode(args.query, conductor)
    elif args.demo:
        demo_mode(conductor)
    else:
        # Default to interactive
        interactive_mode(conductor)


if __name__ == "__main__":
    main()

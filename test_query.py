#!/usr/bin/env python3
"""Test script to debug the weather query issue."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from orchestrator.orchestrator import PrismConductor
from database import init_db

# Initialize database
init_db()

# Create conductor
conductor = PrismConductor()

# Test the problematic query
query = "What's the weather where Raghav works?"
print(f"\n{'='*80}")
print(f"Testing query: {query}")
print(f"{'='*80}\n")

result = conductor.orchestrate(query, auto_approve=True)

print(f"\n{'='*80}")
print("RESULT SUMMARY")
print(f"{'='*80}")
print(f"Status: {result.get('status')}")
print(f"Response: {result.get('response')}")
print(f"\nExecution Log:")
for agent_name, agent_result in result.get("execution_log", []):
    print(f"  {agent_name}:")
    print(f"    Success: {agent_result.get('success')}")
    print(f"    Confidence: {agent_result.get('confidence')}")
    print(f"    Data: {agent_result.get('data')}")
    print(f"    Reasoning: {agent_result.get('reasoning')}")

#!/usr/bin/env python3
"""
PRISM Streamlit UI - Proper Startup Script
Handles path setup and launches the Streamlit application
"""

import sys
import os
from pathlib import Path

# Add src directory to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

# Set working directory
os.chdir(Path(__file__).parent)

print("="*80)
print("PRISM - Polyglot Retrieval Intelligence System")
print("Streamlit Web UI Launcher")
print("="*80)

print("\n[*] Verifying system setup...")

# Check imports
try:
    import streamlit as st
    print("[OK] Streamlit imported")
except ImportError:
    print("[ERROR] Streamlit not found. Run: pip install streamlit")
    sys.exit(1)

try:
    from orchestrator.orchestrator import PrismConductor
    print("[OK] PRISM Orchestrator loaded")
except ImportError as e:
    print(f"[ERROR] Failed to load PRISM: {e}")
    sys.exit(1)

try:
    from database import list_all_employees
    print("[OK] Database module loaded")
except ImportError:
    print("[ERROR] Database module not found")
    sys.exit(1)

print("\n[*] All systems verified!")
print("\n" + "="*80)
print("Launching Streamlit UI...")
print("="*80)
print("\nThe application will open at: http://localhost:8501")
print("Press Ctrl+C to stop\n")

# Change to src directory for proper imports
os.chdir(src_path)

# Import and run streamlit
import subprocess
result = subprocess.run([
    sys.executable, "-m", "streamlit", "run",
    "streamlit_app.py"
])

sys.exit(result.returncode)

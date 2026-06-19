#!/usr/bin/env python3
"""
PRISM Streamlit UI - Correct Launcher
Properly handles working directory and imports
"""

import sys
import os
from pathlib import Path

# Setup paths
project_root = Path(__file__).parent
src_dir = project_root / "src"

print("="*80)
print("PRISM - Streamlit Web UI Launcher")
print("="*80)

print(f"\n[*] Project root: {project_root}")
print(f"[*] Source directory: {src_dir}")

# Add src to path BEFORE changing directory
sys.path.insert(0, str(src_dir))

# Change working directory to src
os.chdir(src_dir)

print(f"[*] Working directory: {os.getcwd()}")
print(f"[*] Python path: {sys.path[0]}")

print("\n[*] Verifying imports...")

# Test imports
try:
    from orchestrator.orchestrator import PrismConductor
    print("[OK] PrismConductor imported")
except ImportError as e:
    print(f"[ERROR] Failed to import PrismConductor: {e}")
    sys.exit(1)

try:
    from database import list_all_employees
    print("[OK] Database module imported")
except ImportError as e:
    print(f"[ERROR] Failed to import database: {e}")
    sys.exit(1)

try:
    import streamlit
    print("[OK] Streamlit imported")
except ImportError as e:
    print(f"[ERROR] Streamlit not found: {e}")
    print("Run: pip install streamlit")
    sys.exit(1)

print("\n" + "="*80)
print("All imports verified! Launching Streamlit UI...")
print("="*80)
print("\nApplication will open at: http://localhost:8501")
print("Press Ctrl+C to stop\n")

# Run streamlit
import subprocess
result = subprocess.run([
    sys.executable, "-m", "streamlit", "run",
    "streamlit_app.py"
])

sys.exit(result.returncode)

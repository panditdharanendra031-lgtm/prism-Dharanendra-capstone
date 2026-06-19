import os
from pathlib import Path

# Try to load env file, skip if not available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Project paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# Create directories if they don't exist
LOGS_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

# Database
DB_PATH = DATA_DIR / "employees.db"

# API Keys
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "demo_key")
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "demo_key")

# Model Configuration
MODEL_ID = "claude-3-5-sonnet-20241022"
TEMPERATURE = 0.7
MAX_TOKENS = 2048

# Critic Thresholds
GROUNDEDNESS_THRESHOLD = 0.80
CONFIDENCE_FALLBACK_THRESHOLD = 0.70

# RAG Configuration
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHROMA_DB_PATH = DATA_DIR / "chroma"

# Logging
LOG_FILE = LOGS_DIR / "prism.log"
LOG_LEVEL = "INFO"

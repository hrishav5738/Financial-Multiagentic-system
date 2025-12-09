"""
Configuration settings for the financial agentic system.
"""
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
SAMPLES_DIR = DATA_DIR / "samples"

# Default settings
DEFAULT_TICKER = "AAPL"
DEFAULT_PERIOD = "6mo"
DEFAULT_INTERVAL = "1d"

# Technical indicator settings
SMA_SHORT_PERIOD = 20
SMA_LONG_PERIOD = 50
RSI_PERIOD = 14

# Risk thresholds
VOLATILITY_LOW = 0.15
VOLATILITY_HIGH = 0.30

# Grounding score weights
GROUNDING_WEIGHTS = {
    "data_match": 0.4,
    "consistency": 0.3,
    "freshness": 0.3
}

# LLM settings (placeholder)
LLM_MODEL = "gemini-pro"
LLM_TEMPERATURE = 0.7
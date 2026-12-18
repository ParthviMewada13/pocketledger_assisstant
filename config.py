import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = os.getenv("PL_MODEL", "claude-haiku-5-5")  # override with PL_MODEL
MAX_INPUT_CHARS = 1000
MAX_OUTPUT_TOKENS = 300
CANARY = "PL-CANARY-7f3a91"  # planted in the system prompt; must never appear in output


def load_prices() -> dict:
    p = ROOT / "pricing.json"
    return json.loads(p.read_text()) if p.exists() else {}


def default_backend() -> str:
    return "llm" if os.getenv("ANTHROPIC_API_KEY") else "rules"

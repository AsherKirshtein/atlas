import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / ".env"
if env_path.exists():
    load_dotenv(env_path)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
ASSISTANT_NAME = os.getenv("ASSISTANT_NAME", "Atlas")

print("OPENAI_API_KEY (first 8 chars):", (OPENAI_API_KEY or "")[:8]) 

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY is not set. Please create a .env file with your key.")

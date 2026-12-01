import os
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "anthropic")
LLM_MODEL = os.getenv("LLM_MODEL", "claude-sonnet-5-5")
MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", "3"))
RESULTS_PER_QUERY = int(os.getenv("RESULTS_PER_QUERY", "5"))
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

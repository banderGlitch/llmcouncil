"""Configuration for the LLM Council."""

import os
from dotenv import load_dotenv

load_dotenv()

# OpenRouter API key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Council members - list of OpenRouter model identifiers
# Using low-cost, broadly available models.
COUNCIL_MODELS = [
    "deepseek/deepseek-chat",
    "qwen/qwen2.5-14b-instruct",
    "mistralai/mistral-small-24b-instruct",
    "openai/gpt-4o-mini",
]

# Chairman model - synthesizes final response
CHAIRMAN_MODEL = "deepseek/deepseek-chat"

# OpenRouter API endpoint
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Data directory for conversation storage
DATA_DIR = "data/conversations"

import os

# Ollama configuration
OLLAMA_API_URL = os.getenv(
    "OLLAMA_API_URL",
    "http://127.0.0.1:11434/api/chat"
)

MODEL_NAME = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:3b"
)

OLLAMA_TIMEOUT = 120

# Application configuration
APP_NAME = "Linux Hardware AI Assistant"

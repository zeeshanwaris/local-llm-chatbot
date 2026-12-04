# %%
OLLAMA_URL = "http://localhost:11434/v1"
SYSTEM_MESSAGE = "You are a helpful assistant."

# The labels shown in the dropdown map to Ollama model names.
MODELS = {
    "GPT-OSS (20B)": "gpt-oss:20b",
    "Llama 3.2": "llama3.2",
}

DEFAULT_MODEL = "GPT-OSS (20B)"
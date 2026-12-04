# %%
from openai import OpenAI

from .config import MODELS, OLLAMA_URL, SYSTEM_MESSAGE


client = OpenAI(
    api_key="ollama",
    base_url=OLLAMA_URL,
)


def get_text(content):
    """Extract text from a Gradio history message."""
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict)
        )

    return ""


def stream_model(message, history, model_label):
    # Start with the assistant's instructions.
    messages = [{"role": "system", "content": SYSTEM_MESSAGE}]

    # Add earlier user and assistant messages.
    for turn in history:
        role = turn.get("role")
        content = get_text(turn.get("content", ""))

        if role in ("user", "assistant") and content:
            messages.append({"role": role, "content": content})

    # Add the message the user just entered.
    messages.append({"role": "user", "content": message})

    # Convert the dropdown label to Ollama's model name.
    model_name = MODELS.get(model_label)
    if model_name is None:
        raise ValueError(f"Unknown model: {model_label}")

    stream = client.chat.completions.create(
        model=model_name,
        messages=messages,
        stream=True,
    )

    # Collect and display the response as it arrives.
    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result
# %%

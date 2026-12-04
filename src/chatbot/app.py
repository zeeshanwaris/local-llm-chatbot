import gradio as gr

from .config import DEFAULT_MODEL, MODELS
from .llm import stream_model


model_selector = gr.Dropdown(
    choices=list(MODELS.keys()),
    value=DEFAULT_MODEL,
    label="Select a model",
)

examples = [
    ["Explain the Transformer architecture to a layperson.", "GPT-OSS (20B)"],
    ["Explain the Transformer architecture to an aspiring AI engineer.", "Llama 3.2"],
]

demo = gr.ChatInterface(
    fn=stream_model,
    #type="messages",
    additional_inputs=[model_selector],
    examples=examples,
    title="Local LLM Chatbot",
    flagging_mode="never",
)

demo.launch(inbrowser=True)
# Local LLM Chatbot

A simple local chatbot application built with Python, Gradio, and Ollama.  
It lets you select a model and chat through a browser-based interface with streamed responses.

## Features

- Browser-based chat UI with Gradio
- Model selection dropdown
- Streaming responses
- Supports local Ollama models
- Simple and lightweight project structure

## Prerequisites

Before running the project, make sure you have:

- Python 3.12 or newer
- `uv` installed
- Ollama installed and running locally

## Setup

### 1. Clone the repository
    
### 2. Install dependencies

Use `uv` to create the environment and install the dependencies:

### 3. Start Ollama

Make sure the Ollama service is running locally.

Pull the models used by the app if they are not already available:

## Run the application

Start the chatbot using `uv`:

This will launch the Gradio interface in your browser.

## Available Models

The app currently provides these model options:

- **GPT-OSS (20B)** → `gpt-oss:20b`
- **Llama 3.2** → `llama3.2`

## Configuration

The application is configured to use the local Ollama endpoint:

- `http://localhost:11434/v1`

You can adjust model names or the system prompt in the configuration file if needed.

## Project Structure

- `src/chatbot/app.py` — launches the Gradio UI
- `src/chatbot/llm.py` — handles chat streaming and model calls
- `src/chatbot/config.py` — stores model and runtime configuration
- `src/chatbot/__init__.py` — package initialization

## Troubleshooting

### Ollama is not responding
Make sure Ollama is installed, running, and reachable at the default local endpoint.

### Model not found
If the selected model is missing, pull it using:

### Gradio app does not open
The app is launched with `inbrowser=True`, but you can also copy the local URL shown in the terminal into your browser manually.

## License

Add your license information here.
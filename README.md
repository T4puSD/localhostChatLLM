# Ollama Chat with Custom Spinner

A Python project demonstrating Ollama integration with custom loading spinner implementations for both synchronous and asynchronous operations.

## Prerequisites

- **Python 3.14+**
- **Ollama installed and running locally**

  Ensure Ollama is up and running before using this project:

  ```bash
  ollama serve
  ```

  By default, the app uses the `lfm2.5-thinking:1.2b` model. If not available locally, it will be pulled automatically on first run.

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd 2026-04-06-ollama-api-python

# Install dependencies
uv sync
```

## Usage

### CLI Demo (Synchronous)

Run the synchronous chat demo with streaming responses and a loading spinner:

```bash
uv run cli
```

This demo:
- Checks if the model is available locally
- Auto-pulls the model if not available (with spinner during download)
- Streams chat responses with a loading spinner

### Async Demo (Interactive Chat)

Run the interactive async chat application:

```bash
uv run async-demo
```

This demo:
- Provides an interactive REPL for chatting with the model
- Uses async spinner for loading states
- Type `q` to quit, `d` to dump conversation history

## Project Structure

```
src/
├── spinner/
│   └── spinner.py    # Spinner and AsyncSpinner implementations
├── cli/
│   └── main.py       # Synchronous Ollama chat demo
├── async_demo/
│   └── main.py       # Asynchronous interactive chat demo
└── core/
    └── config.py     # Application settings
```

## Features

- **Custom Spinner Classes**: `Spinner` (sync) and `AsyncSpinner` (async) with context manager support
- **Auto Model Management**: Automatically pulls models when not available locally
- **Streaming Responses**: Real-time streaming of Ollama responses
- **Both Sync and Async**: Full support for synchronous and asynchronous applications

## Dependencies

- [Ollama](https://ollama.com) - Python SDK for Ollama
- pydantic-settings - Settings management
- dotenv - Environment variable loading
- aioconsole - Async console I/O (for async demo)

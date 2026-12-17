# Mathematical AI Agent

An AI-powered mathematical assistant built with Python, LangChain, and a locally running Qwen model.

The agent understands mathematical requests and uses specialized tools to perform calculations, solve equations, differentiate expressions, and integrate functions.

## Features

- Basic arithmetic operations: Addition, subtraction, multiplication, and division.
- Multi-step calculations using a dedicated calculation tool.
- Algebraic equation solving.
- Symbolic differentiation.
- Symbolic integration.
- Input validation and error handling.
- Local LLM inference using Ollama and Qwen 2.5.

## Tech Stack

- Python
- LangChain
- LangChain Ollama
- Qwen 2.5 7B
- Ollama
- SymPy
- Pytest

## Project Structure

```text
Mathematical-AI-Agent/
├── agent/
│   ├── __init__.py
│   └── calculator.py
├── tools/
│   ├── __init__.py
│   └── test_math_tools.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or later
- Ollama installed
- Qwen 2.5 7B model

## Installation

1. Clone the repository:

```bash
git clone https://github.com/mohanadsaber444/Mathematical-AI-Agent.git
cd Mathematical-AI-Agent
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Download the Qwen model:

```bash
ollama pull qwen2.5:7b
```

5. Start Ollama and run the agent:

```bash
python main.py
```

## Testing

Run the automated tests:

```bash
pytest -v
```

## Example Tasks

```text
Add 15, 25, and 30.
```

```text
Solve x**2 - 5*x + 6 = 0.
```

```text
Differentiate x**3 + 2*x**2 + 5.
```

```text
Integrate x**3 + 2*x.
```

## Project Status

The core mathematical tools, AI agent integration, and automated tests are implemented.

This project is part of my practical learning journey in AI agents and tool-based LLM applications.

## Author

Mohanned Saber

AI Engineer | RAG & AI Agents | Python & LLMs

GitHub: https://github.com/mohanadsaber444
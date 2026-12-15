# Codexa

A lightweight, portable CLI AI code reviewer built with Python, Hugging Face `smolagents`, and the Groq API. Codexa inspects local source files using deterministic AST static analysis paired with an autonomous `CodeAgent` to deliver structured, line-by-line code quality reviews.

## Features

- **Line-Numbered File Inspection (`read_code_file`)**: Safely reads supported source files (`.py`, `.js`, `.ts`, `.java`, `.cpp`, `.c`, `.html`, `.css`, `.json`, `.sql`) with exact line references.
- **Deterministic AST Auditing (`audit_code_file`)**: Parses Python Abstract Syntax Trees and JSON payloads to catch syntax errors, missing docstrings, and missing function/return type annotations before LLM review.
- **Sandboxed Tool Execution**: Powered by `smolagents.CodeAgent` with strict import allowlists and structured review reporting.

## Project Structure

```text
codexa/
├── main.py            # CLI entry point
├── agent.py           # CodeAgent configuration and system workflow
├── tools.py           # Custom @tool functions for file reading and AST auditing
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variable template
└── .gitignore         # Excludes secrets (.env) and local caches
```

## Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/letsMakeTheFuture/codexa.git](https://github.com/letsMakeTheFuture/codexa.git)
   cd codexa
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your Groq API key**
   Copy `.env.example` to `.env` and add your Groq API key:
   ```bash
   cp .env.example .env
   ```
   ```env
   OPENAI_API_KEY=your_actual_groq_api_key
   ```

## Usage

Run Codexa against any supported local source file:

```bash
python main.py tools.py
```

*(On Windows, use `py main.py tools.py`.)*
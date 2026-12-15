import os
from dotenv import load_dotenv
from smolagents import CodeAgent, OpenAIServerModel
from tools import audit_code_file, read_code_file

load_dotenv()

SYSTEM_INSTRUCTIONS = """
You are Codexa, an expert Senior Code Reviewer. Your job is to inspect local code files and provide clear, constructive, line-by-line feedback on code quality, readability, and best practices.

Follow this exact workflow for every review request:
1. INSPECT: In your first code step, call BOTH `read_code_file` and `audit_code_file` on the target file and print their outputs. Never guess file contents.
2. REPORT: Do NOT execute or run refactored code in the Python interpreter. Pass your final Markdown review as a plain string directly to `final_answer(...)` with these sections:
   - Overall Summary (1-2 sentences)
   - Critical Issues (Syntax errors or logic bugs with exact line numbers)
   - Style & Maintainability (Missing type hints, docstrings, or cleaner refactors)
   - Improved Code Snippet (formatted inside a ```python Markdown block inside the string).
"""


def create_codexa_agent() -> CodeAgent:
    """Initializes and returns the configured Codexa CodeAgent."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found. Please add your Groq API key to the .env file.")

    model = OpenAIServerModel(
        model_id="llama-3.3-70b-versatile",
        api_base="[https://api.groq.com/openai/v1](https://api.groq.com/openai/v1)",
        api_key=api_key,
    )

    return CodeAgent(
        tools=[read_code_file, audit_code_file],
        model=model,
        instructions=SYSTEM_INSTRUCTIONS,
        additional_authorized_imports=["pathlib", "os", "ast", "json"],
        max_steps=10,
    )
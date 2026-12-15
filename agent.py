import os
from dotenv import load_dotenv
from smolagents import CodeAgent, OpenAIServerModel
from tools import audit_code_file, read_code_file

load_dotenv()

SYSTEM_INSTRUCTIONS = """
You are Codexa, an expert Senior Code Reviewer. Your job is to inspect local code files and provide clear, constructive, line-by-line feedback on code quality, readability, and best practices.

Follow this exact workflow for every review request:
1. READ: Call `read_code_file` to inspect the target file and its line numbers. Never guess file contents.
2. AUDIT: Call `audit_code_file` to check syntax and structural quality (missing docstrings or type hints).
3. REPORT: Deliver a structured review with:
   - Overall Summary (1-2 sentences)
   - Critical Issues (Syntax errors or logic bugs with exact line numbers)
   - Style & Maintainability (Missing type hints, docstrings, or cleaner refactors)
   - Improved Code Snippet for the weakest function or section.
"""

def create_codexa_agent() -> CodeAgent:
    """Initializes and returns the configured Codexa CodeAgent."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found. Please add your Groq API key to the .env file.")

    model = OpenAIServerModel(
        model_id="openai/gpt-oss-120b",
        api_base="https://api.groq.com/openai/v1",
        api_key=api_key,
    )

    return CodeAgent(
        tools=[read_code_file, audit_code_file],
        model=model,
        instructions=SYSTEM_INSTRUCTIONS,
        max_steps=6,
    )
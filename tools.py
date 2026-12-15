import ast
import json
import os
from smolagents import tool

SUPPORTED_EXTENSIONS = {".py", ".js", ".ts", ".java", ".cpp", ".c", ".html", ".css", ".json", ".sql"}


@tool
def read_code_file(file_path: str) -> str:
    """
    Reads a source code file from the local filesystem and returns its contents with line numbers.

    Args:
        file_path: The relative or absolute path to the code file to inspect.
    """
    if not os.path.isfile(file_path):
        return f"Error: File '{file_path}' does not exist."

    ext = os.path.splitext(file_path)[1].lower()
    if ext not in SUPPORTED_EXTENSIONS:
        return f"Error: '{ext}' is not a supported code file."

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    numbered_lines = [f"{i} | {line.rstrip()}" for i, line in enumerate(lines, start=1)]
    return "\n".join(numbered_lines)


@tool
def audit_code_file(file_path: str) -> str:
    """
    Checks a code file for syntax errors and audits Python functions for missing docstrings or type hints.

    Args:
        file_path: The relative or absolute path to the code file to audit.
    """
    if not os.path.isfile(file_path):
        return f"Error: File '{file_path}' does not exist."

    ext = os.path.splitext(file_path)[1].lower()
    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()

    if ext == ".json":
        try:
            json.loads(source)
            return "Syntax OK: Valid JSON format."
        except json.JSONDecodeError as e:
            return f"Syntax Error in JSON at line {e.lineno}: {e.msg}"

    if ext != ".py":
        return f"Automated AST audit is only available for .py and .json files. Perform a manual review of the {ext} code."

    try:
        tree = ast.parse(source, filename=file_path)
    except SyntaxError as e:
        return f"Syntax Error at line {e.lineno}: {e.msg}"

    findings = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if ast.get_docstring(node) is None:
                findings.append(f"Line {node.lineno}: Function '{node.name}' is missing a docstring.")
            missing_args = [arg.arg for arg in node.args.args if arg.annotation is None and arg.arg != "self"]
            if missing_args:
                findings.append(f"Line {node.lineno}: Function '{node.name}' is missing type hints on: {', '.join(missing_args)}.")
            if node.returns is None:
                findings.append(f"Line {node.lineno}: Function '{node.name}' is missing a return type hint.")

    if not findings:
        return "Syntax OK: No missing docstrings or type hints found."

    return "Syntax OK. Quality audit findings:\n" + "\n".join(f"- {item}" for item in findings)
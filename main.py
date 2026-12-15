import sys
from agent import create_codexa_agent


def main() -> None:
    """Runs Codexa from the command line against a target code file."""
    if len(sys.argv) < 2:
        print("Usage: py main.py <path_to_code_file>")
        sys.exit(1)

    target_file = sys.argv[1]
    print(f"Codexa is inspecting '{target_file}'...\n")

    agent = create_codexa_agent()
    prompt = f"Please review the code file at '{target_file}' and provide your structured feedback."
    result = agent.run(prompt)

    print("\n=== Codexa Review Report ===\n")
    print(result)


if __name__ == "__main__":
    main()
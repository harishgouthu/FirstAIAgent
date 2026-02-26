"""Command-line interface for the First AI Agent."""

from __future__ import annotations

from first_ai_agent.agent import FirstAIAgent


def main() -> None:
    agent = FirstAIAgent()
    print("First AI Agent started. Type 'help' or 'exit'.")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Agent: Goodbye!")
            break

        response = agent.reply(user_input)
        print(f"Agent ({response.source}): {response.text}")


if __name__ == "__main__":
    main()

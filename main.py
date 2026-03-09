"""
Context-Aware Personal Executive Agent — Main Entry Point
===========================================================
Interactive CLI for querying your personal "Memory Layer" agent.

Usage:
    python main.py            → Uses OpenAI API (requires OPENAI_API_KEY in .env)
    python main.py --demo     → Runs in demo mode (no API key needed)
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def _build_agent(demo_mode: bool):
    """Create and return the appropriate agent instance."""
    if demo_mode:
        from demo_agent import DemoAgent
        return DemoAgent()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your-api-key-here":
        print("=" * 60)
        print("  [WARNING] OPENAI_API_KEY not set - launching in DEMO mode.")
        print("     (Set it in .env to use the full LLM-powered agent)")
        print("=" * 60)
        from demo_agent import DemoAgent
        return DemoAgent()

    from agent import ExecutiveAgent
    model = os.getenv("MODEL_NAME", "gpt-4o-mini")
    return ExecutiveAgent(api_key=api_key, model=model)


def main():
    demo_mode = "--demo" in sys.argv

    agent = _build_agent(demo_mode)
    mode_label = "DEMO" if isinstance(agent, __import__("demo_agent").DemoAgent) else "LLM"

    print()
    print("=" * 60)
    print("  [BRAIN] Context-Aware Personal Executive Assistant")
    print(f"  Your intelligent Memory Layer  [{mode_label} Mode]")
    print("=" * 60)
    print()
    print("  Data Sources Available:")
    print("    [EMAIL] Emails          [NOTES] Meeting Notes")
    print("    [DECIDE] Decisions Log  [TRACKER] Event Planning")
    print()
    print("  Type your question or 'quit' to exit.")
    print("=" * 60)

    while True:
        print()
        user_input = input("You: ").strip()

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("\nGoodbye!")
            break

        print("\n[SEARCHING] Searching your data sources...\n")

        try:
            answer = agent.ask(user_input)
            print(f"\n[ASSISTANT]:\n{answer}")
        except Exception as e:
            print(f"\n[ERROR]: {e}")


if __name__ == "__main__":
    main()

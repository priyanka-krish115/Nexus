"""
Demo Runner — Runs predefined queries to showcase the agent's capabilities.
No user input required. Works without an API key.
"""

from demo_agent import DemoAgent


DEMO_QUERIES = [
    "Remind me what we decided about the logistics for the event",
    "What emails did Sarah send about the gala?",
    "What happened in the sprint planning meeting?",
    "What's the budget status for event planning?",
    "Who is handling entertainment and what was decided?",
    "What are the pending tasks for the gala?",
    "Tell me about the Acme Corp partnership",
    "What is the remote work policy?",
]


def main():
    agent = DemoAgent()

    print()
    print("=" * 70)
    print("  [BRAIN] Context-Aware Personal Executive Assistant - DEMO RUN")
    print("=" * 70)
    print()
    print("  This demo shows how the agent routes natural language queries")
    print("  to the correct data source(s) using tool/function calling.")
    print()
    print("  Data Sources:")
    print("    [EMAIL]    emails.csv          -> Email inbox")
    print("    [NOTES]    meeting_notes.txt   -> Meeting minutes")
    print("    [DECIDE]   decisions_log.txt   -> Decisions log")
    print("    [TRACKER]  event_planning.csv  -> Event task tracker")
    print()
    print("=" * 70)

    for i, query in enumerate(DEMO_QUERIES, 1):
        print(f"\n{'-' * 70}")
        print(f"  Query {i}/{len(DEMO_QUERIES)}: \"{query}\"")
        print(f"{'-' * 70}\n")

        answer = agent.ask(query)
        print(f"[ASSISTANT]:\n{answer}\n")

    print("=" * 70)
    print("  [DONE] Demo complete! All 8 queries processed successfully.")
    print("=" * 70)


if __name__ == "__main__":
    main()

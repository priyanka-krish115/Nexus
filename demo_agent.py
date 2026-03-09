"""
Demo Agent — Offline keyword-based routing for demonstration.
Simulates the LLM's tool-selection logic using keyword matching,
so the project can run end-to-end without an API key.
"""

from tools.email_search import search_emails
from tools.text_search import search_meeting_notes, search_decisions_log
from tools.csv_search import search_event_planning


# Keywords that suggest which tool(s) to invoke
EMAIL_KEYWORDS = [
    "email", "mail", "sent", "received", "message", "inbox",
    "from", "wrote", "confirmed", "reply", "forward", "subject",
    "sarah email", "mike email", "priya email",
]
MEETING_KEYWORDS = [
    "meeting", "discussed", "discussion", "minutes", "agenda",
    "attendees", "action item", "sprint", "standup", "sync",
    "talked about", "brought up",
]
DECISION_KEYWORDS = [
    "decided", "decision", "chose", "selected", "approved",
    "rationale", "why did we", "policy", "what was decided",
]
EVENT_KEYWORDS = [
    "event", "gala", "task", "budget", "deadline", "status",
    "planning", "logistics", "venue", "catering", "transport",
    "entertainment", "decoration", "photo booth", "invitation",
    "assigned", "shuttle", "band", "av", "photographer",
]


def _score(query_lower: str, keywords: list[str]) -> int:
    """Return how many keyword phrases match inside the query."""
    return sum(1 for kw in keywords if kw in query_lower)


def _pick_tools(query: str) -> list[dict]:
    """
    Decide which tools to call based on keyword scoring.
    Returns a list of dicts: [{"name": ..., "query": ...}, ...]
    """
    q = query.lower()

    scores = {
        "search_emails": _score(q, EMAIL_KEYWORDS),
        "search_meeting_notes": _score(q, MEETING_KEYWORDS),
        "search_decisions_log": _score(q, DECISION_KEYWORDS),
        "search_event_planning": _score(q, EVENT_KEYWORDS),
    }

    # Always call at least the top-scoring tool; include others if they also scored
    max_score = max(scores.values())
    if max_score == 0:
        # Fallback: search everything
        return [{"name": name, "query": query} for name in scores]

    selected = [
        {"name": name, "query": query}
        for name, sc in scores.items()
        if sc > 0
    ]
    return selected if selected else [{"name": "search_emails", "query": query}]


TOOL_FUNCTIONS = {
    "search_emails": search_emails,
    "search_meeting_notes": search_meeting_notes,
    "search_decisions_log": search_decisions_log,
    "search_event_planning": search_event_planning,
}


class DemoAgent:
    """Offline agent that mimics LLM tool-routing via keyword matching."""

    def ask(self, user_query: str) -> str:
        tools_to_call = _pick_tools(user_query)

        print(f"  [Router] Identified {len(tools_to_call)} relevant source(s):")
        for t in tools_to_call:
            print(f"    [TOOL] {t['name']}")
        print()

        all_results = []
        for t in tools_to_call:
            fn = TOOL_FUNCTIONS[t["name"]]
            result = fn(t["query"])
            all_results.append(f"── {t['name']} ──\n{result}")

        combined = "\n\n".join(all_results)

        # Build a simple summary header
        summary = (
            f"I searched {len(tools_to_call)} data source(s) for your query "
            f"\"{user_query}\". Here is what I found:\n\n{combined}"
        )
        return summary

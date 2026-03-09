"""Tool for searching through text documents (meeting notes, decisions log)."""

import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def search_meeting_notes(query: str) -> str:
    """
    Search through meeting notes for content matching the query.
    Splits notes by meeting and returns relevant sections.
    """
    filepath = os.path.join(DATA_DIR, "meeting_notes.txt")
    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    # Split into individual meeting sections
    meetings = content.split("============================================\n")
    # Group into pairs (header + content)
    meeting_blocks = []
    for i in range(1, len(meetings), 2):
        header = meetings[i].strip()
        body = meetings[i + 1].strip() if i + 1 < len(meetings) else ""
        meeting_blocks.append(f"{header}\n{body}")

    query_lower = query.lower()
    results = []
    for block in meeting_blocks:
        if any(word in block.lower() for word in query_lower.split()):
            results.append(block)

    if not results:
        return "No matching meeting notes found."
    return f"Found {len(results)} relevant meeting note(s):\n\n" + "\n\n---\n\n".join(results)


def search_decisions_log(query: str) -> str:
    """
    Search through the decisions log for entries matching the query.
    Returns matching decision entries.
    """
    filepath = os.path.join(DATA_DIR, "decisions_log.txt")
    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    # Split into individual decision entries
    entries = content.split("\n\n")
    query_lower = query.lower()
    results = []

    for entry in entries:
        entry = entry.strip()
        if entry and any(word in entry.lower() for word in query_lower.split()):
            results.append(entry)

    if not results:
        return "No matching decisions found."
    return f"Found {len(results)} relevant decision(s):\n\n" + "\n\n---\n\n".join(results)

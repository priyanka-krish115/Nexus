"""Tool for searching through CSV-based structured data (event planning, tasks)."""

import csv
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def search_event_planning(query: str) -> str:
    """
    Search through the event planning tracker (CSV) for tasks matching the query.
    Returns matching tasks with their status, assignee, budget, and deadlines.
    """
    filepath = os.path.join(DATA_DIR, "event_planning.csv")
    query_lower = query.lower()
    results = []

    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            searchable = " ".join(row.values()).lower()
            if any(word in searchable for word in query_lower.split()):
                results.append(
                    f"Task: {row['task']}\n"
                    f"Assigned To: {row['assigned_to']}\n"
                    f"Status: {row['status']}\n"
                    f"Deadline: {row['deadline']}\n"
                    f"Budget: {row['budget']}\n"
                    f"Notes: {row['notes']}"
                )

    if not results:
        return "No matching event planning tasks found."
    return f"Found {len(results)} task(s):\n\n" + "\n\n---\n\n".join(results)

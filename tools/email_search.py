"""Tool for searching through email data (CSV-based email store)."""

import csv
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "emails.csv")


def search_emails(query: str) -> str:
    """
    Search through the email database for messages matching the query.
    Searches across subject, body, from, and to fields.
    """
    query_lower = query.lower()
    results = []

    with open(DATA_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            searchable = f"{row['subject']} {row['body']} {row['from']} {row['to']}".lower()
            if query_lower in searchable or any(
                word in searchable for word in query_lower.split()
            ):
                results.append(
                    f"From: {row['from']}\n"
                    f"To: {row['to']}\n"
                    f"Date: {row['date']}\n"
                    f"Subject: {row['subject']}\n"
                    f"Body: {row['body']}\n"
                )

    if not results:
        return "No matching emails found."
    return f"Found {len(results)} email(s):\n\n" + "\n---\n".join(results)

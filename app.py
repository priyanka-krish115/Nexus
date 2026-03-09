"""
Flask Web Server for the Context-Aware Personal Executive Agent.
Serves a chat UI and handles queries via the DemoAgent.
"""

import os
import sys
from flask import Flask, request, jsonify, send_from_directory

# Ensure project root is on path
sys.path.insert(0, os.path.dirname(__file__))

from demo_agent import DemoAgent

app = Flask(__name__, static_folder="static")
agent = DemoAgent()


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"error": "Empty query"}), 400

    # Get tools picked (for display)
    from demo_agent import _pick_tools, TOOL_FUNCTIONS
    tools_to_call = _pick_tools(query)

    tools_used = [t["name"] for t in tools_to_call]

    # Get results from each tool
    sources = []
    for t in tools_to_call:
        fn = TOOL_FUNCTIONS[t["name"]]
        result = fn(t["query"])
        sources.append({"tool": t["name"], "result": result})

    # Build summary
    answer = agent.ask(query)

    return jsonify({
        "answer": answer,
        "tools_used": tools_used,
        "sources": sources,
    })


if __name__ == "__main__":
    print("\n  [SERVER] Starting Context-Aware Agent Web UI...")
    print("  [SERVER] Open http://127.0.0.1:5000 in your browser\n")
    app.run(debug=False, host="127.0.0.1", port=5000)

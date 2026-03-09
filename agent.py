"""
Context-Aware Personal Executive Agent
=======================================
Uses OpenAI Function Calling to intelligently route user queries
to the appropriate data source (Emails, Meeting Notes, Decisions Log,
Event Planning Tracker).
"""

import json
from openai import OpenAI
from tools.email_search import search_emails
from tools.text_search import search_meeting_notes, search_decisions_log
from tools.csv_search import search_event_planning

# ---------- Tool definitions for OpenAI Function Calling ----------

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_emails",
            "description": (
                "Search through the email inbox for relevant messages. "
                "Use this when the user asks about email conversations, "
                "communications, messages sent/received, confirmations, "
                "or updates shared via email."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to find relevant emails.",
                    }
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_meeting_notes",
            "description": (
                "Search through meeting notes and minutes. "
                "Use this when the user asks about discussions, meeting outcomes, "
                "what was talked about, action items, sprint planning, "
                "or team sync summaries."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to find relevant meeting notes.",
                    }
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_decisions_log",
            "description": (
                "Search through the decisions log. "
                "Use this when the user asks about decisions that were made, "
                "what was decided, rationale behind choices, approvals, "
                "or policy changes."
            ),
            "parameters": {
                "type": "object",
                "properties": {+
                    "query": {
                        "type": "string",
                        "description": "The search query to find relevant decisions.",
                    }
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_event_planning",
            "description": (
                "Search through the event planning tracker. "
                "Use this when the user asks about event tasks, budgets, "
                "task assignments, deadlines, event status, or logistics tracking."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query to find relevant event planning tasks.",
                    }
                },
                "required": ["query"],
            },
        },
    },
]

# ---------- Map function names to actual Python callables ----------

TOOL_FUNCTIONS = {
    "search_emails": search_emails,
    "search_meeting_notes": search_meeting_notes,
    "search_decisions_log": search_decisions_log,
    "search_event_planning": search_event_planning,
}

# ---------- System prompt ----------

SYSTEM_PROMPT = """You are a Context-Aware Personal Executive Assistant — a "Memory Layer" \
that helps users retrieve information scattered across multiple data sources.

You have access to the following tools:
1. **search_emails** — Search the user's email inbox (communications, confirmations, updates).
2. **search_meeting_notes** — Search meeting minutes (discussions, action items, agendas).
3. **search_decisions_log** — Search the decisions log (what was decided, rationale, approvals).
4. **search_event_planning** — Search the event planning tracker (tasks, budgets, deadlines, statuses).

**Instructions:**
- Analyze the user's query to determine which data source(s) are most likely to contain the answer.
- You may call MULTIPLE tools if the query spans different sources.
- After receiving tool results, synthesize the information into a clear, concise answer.
- Always mention where you found the information (e.g., "According to the email from Sarah on Feb 15...").
- If no relevant information is found, let the user know honestly.
- Be friendly, professional, and concise.
"""


class ExecutiveAgent:
    """The main agent that processes user queries using OpenAI function calling."""

    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.conversation_history = [{"role": "system", "content": SYSTEM_PROMPT}]

    def _execute_tool(self, name: str, arguments: dict) -> str:
        """Execute a tool by name with the given arguments."""
        func = TOOL_FUNCTIONS.get(name)
        if func is None:
            return f"Error: Unknown tool '{name}'"
        return func(**arguments)

    def ask(self, user_query: str) -> str:
        """
        Process a user query: send to LLM, handle function calls, return final answer.
        """
        self.conversation_history.append({"role": "user", "content": user_query})

        # Step 1: Send user message to the LLM with tool definitions
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation_history,
            tools=TOOLS,
            tool_choice="auto",
        )

        message = response.choices[0].message

        # Step 2: Handle tool calls in a loop (the LLM may call multiple tools)
        while message.tool_calls:
            # Add the assistant's message (with tool calls) to history
            self.conversation_history.append(message)

            # Execute each tool call and collect results
            for tool_call in message.tool_calls:
                fn_name = tool_call.function.name
                fn_args = json.loads(tool_call.function.arguments)

                print(f"  🔧 Calling tool: {fn_name}({fn_args})")

                result = self._execute_tool(fn_name, fn_args)

                # Add tool result to conversation
                self.conversation_history.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result,
                    }
                )

            # Step 3: Send tool results back to LLM for synthesis
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                tools=TOOLS,
                tool_choice="auto",
            )
            message = response.choices[0].message

        # Step 4: Add final assistant response to history and return
        self.conversation_history.append(message)
        return message.content

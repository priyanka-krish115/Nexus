# 🧠 Context-Aware Personal Executive Assistant

> **Problem Statement #3** — A "Memory Layer" agent that searches across fragmented data sources (Emails, Meeting Notes, Decisions, CSVs) using **Tool/Function Calling** to answer natural language queries.

---

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                   USER QUERY                        │
│  "Remind me what we decided about event logistics"  │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│              LLM (GPT-4o-mini)                      │
│         Analyzes query intent and decides            │
│         WHICH tool(s) to call                       │
└───┬──────────┬──────────┬──────────┬────────────────┘
    │          │          │          │
    ▼          ▼          ▼          ▼
┌────────┐ ┌────────┐ ┌────────┐ ┌────────────┐
│ Search │ │ Search │ │ Search │ │  Search    │
│ Emails │ │Meeting │ │Decision│ │  Event     │
│ (CSV)  │ │ Notes  │ │  Log   │ │  Tracker   │
│        │ │ (TXT)  │ │ (TXT)  │ │  (CSV)     │
└────────┘ └────────┘ └────────┘ └────────────┘
    │          │          │          │
    ▼          ▼          ▼          ▼
┌─────────────────────────────────────────────────────┐
│          LLM synthesizes results                    │
│     into a coherent, sourced answer                 │
└─────────────────────────────────────────────────────┘
```

## Project Structure

```
context_aware_agent/
├── data/
│   ├── emails.csv              ← 10 simulated emails (inbox)
│   ├── meeting_notes.txt       ← 4 meeting transcripts
│   ├── decisions_log.txt       ← 8 organizational decisions
│   └── event_planning.csv      ← 10 event tasks with status & budget
├── tools/
│   ├── __init__.py
│   ├── email_search.py         ← Tool: search emails by keyword
│   ├── text_search.py          ← Tool: search meeting notes & decisions
│   └── csv_search.py           ← Tool: search event planning tracker
├── agent.py                    ← Core agent (OpenAI Function Calling)
├── demo_agent.py               ← Demo agent (keyword routing, no API key)
├── main.py                     ← Interactive CLI (both modes)
├── run_demo.py                 ← Auto-run 8 demo queries
├── requirements.txt
├── .env                        ← Your OpenAI API key
└── README.md
```

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Demo (no API key needed)
```bash
python run_demo.py            # Auto-runs 8 queries
python main.py --demo         # Interactive demo mode
```

### 3. Run with OpenAI (full LLM-powered mode)
```bash
# Set your API key in .env
echo OPENAI_API_KEY=sk-your-key-here > .env

python main.py                # Interactive with GPT-4o-mini
```

## How It Works

### Agentic Requirement: Tools/Function Calling

The agent uses **OpenAI's Function Calling API** to decide which tool to invoke based on the user's natural language query:

| Tool | Data Source | When It's Called |
|------|------------|-----------------|
| `search_emails` | `emails.csv` | Questions about messages, confirmations, communications |
| `search_meeting_notes` | `meeting_notes.txt` | Questions about discussions, agendas, action items |
| `search_decisions_log` | `decisions_log.txt` | Questions about decisions, rationale, approvals |
| `search_event_planning` | `event_planning.csv` | Questions about tasks, budgets, deadlines, status |

The LLM can call **multiple tools** in a single query when information spans sources.

### Example Queries

| Query | Tool(s) Called |
|-------|---------------|
| "What we decided about event logistics" | `search_decisions_log` + `search_event_planning` |
| "What emails did Sarah send?" | `search_emails` |
| "What happened in sprint planning?" | `search_meeting_notes` |
| "What's the budget for the gala?" | `search_event_planning` |
| "Tell me about Acme Corp" | All 4 tools (broad query) |

## Key Components

### `agent.py` — The LLM-Powered Agent
- Defines 4 tools in OpenAI function-calling format
- Sends user query + tool definitions to GPT-4o-mini
- LLM autonomously picks which tool(s) to call
- Executes tool calls, sends results back to LLM for synthesis
- Maintains conversation history for multi-turn context

### `demo_agent.py` — Offline Demo Agent
- Keyword-based routing that simulates the LLM's decision-making
- Works without any API key for demonstration purposes
- Shows the same tool-selection → search → respond pipeline

### `tools/` — The Searchable Data Sources
- Each tool reads from a different simulated data source
- Keyword-based search within each source
- Returns formatted, human-readable results

## Sample Output

```
You: Remind me what we decided about the logistics for the event

🤔 Searching your data sources...

  [Router] Identified 2 relevant source(s):
    🔧 search_decisions_log
    🔧 search_event_planning

🤖 Assistant:
Based on the decisions log and event tracker, here's what was decided:
- Venue: Grand Hyatt ballroom (March 28) — $5,000
- Transportation: 2 shuttle buses at 6 PM & 6:30 PM — $800
- Catering: FreshBite, 3-course dinner — $3,500
- AV: SoundPro (projector, mics, speakers) — $2,500
- Entertainment: Jazz band 'Blue Notes' + photo booth — $2,400
- Decorations: "Starlight Elegance" theme (in progress)
- Total budget used: $12,700 of $15,000
```

## Technologies Used
- **Python 3.10+**
- **OpenAI API** (GPT-4o-mini with Function Calling)
- **python-dotenv** for environment management

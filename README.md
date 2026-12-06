# ServiceMate (Variant V20 — Library Services & Changing Rules)

BITS AIMLCZG521 Group Assignment 1: a tool-using conversational agent with persistent SQLite state/memory, policy rule versioning, PII-redacted JSONL audit logging, and an OpenAI-compatible LLM client (Gemini / Groq).

## Team Ownership

| Member | Scope | Primary Modules |
| :--- | :--- | :--- |
| **Member A (Lead)** | Agent core, tool loop, LLM client, rule engine | `src/servicemate/config.py`, `llm.py`, `agent.py`, `tools.py`, `rules.py` |
| **Member B** | NLU, evaluation harness, token/cost tracking | `src/servicemate/nlu.py`, `eval.py`, `cost.py`, `tests/` |
| **Member C** | SQLite state, memory store, PII redaction & JSONL logger | `src/servicemate/db.py`, `memory.py`, `privacy.py`, `logger.py` |

## Architecture Rules

- All production code lives in `src/servicemate/*.py`; notebooks in `notebooks/` only import and call package functions.
- SQLite is the single backend for library catalog/records, conversation state, and memory.
- Every LLM and tool call is logged to `logs/events.jsonl` with PII redacted.
- Synthetic data only; zero hardcoded secrets.

## Setup & Run (Linux Jupyter VDI / Local)

```bash
# 1. Clone the repository
git clone <your-repo-url> servicemate
cd servicemate

# 2. (Optional in local dev) Create a Python 3.10 virtual environment
python3.10 -m venv .venv
source .venv/bin/activate

# 3. Install pinned dependencies and editable package
pip install --no-cache-dir -r requirements.txt
pip install --no-deps -e .

# 4. Configure environment variables
cp .env.example .env
# Edit .env and add GEMINI_API_KEY and/or GROQ_API_KEY

# 5. Run the test suite
pytest -q

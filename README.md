# Relay — AI IT Helpdesk Agent

An applied GenAI portfolio project: an IT service desk that retrieves relevant troubleshooting guidance, generates a grounded response through an LLM, and lets users create, assign, resolve or escalate service tickets.

## Quick start (Windows PowerShell)
1. Open the project directory in VS Code.
2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Set your own API key and model in the terminal (do not commit a key).

```powershell
$env:OPENAI_API_KEY="YOUR_KEY"
$env:OPENAI_MODEL="gpt-4o-mini"
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

4. Open http://127.0.0.1:8000. The header changes to **LLM connected** when the server detects a key. It does not validate the key until a request is made. If you omit the key, local demo mode remains usable without model costs.

For macOS/Linux, use `source .venv/bin/activate` and `export OPENAI_API_KEY="YOUR_KEY"`. An OpenAI API account with available credits is separate from a ChatGPT subscription. Optional `OPENAI_BASE_URL` can point to a compatible server you trust.

## How it works
```text
User issue → browser UI → POST /api/assist → TF-IDF retrieval
                                         → top 3 knowledge articles
                                         → LLM with grounded prompt
                                         → answer + sources + triage
                                         → human-confirmed ticket action
```

- Frontend: HTML, CSS and vanilla JavaScript, responsive accessible controls.
- Backend: Python, FastAPI, Pydantic, standard-library HTTPS request.
- Retrieval: token counts and lightweight TF-IDF cosine similarity. It is lexical retrieval, not semantic embeddings or a vector database.
- Generation: chat completions API, with reference document IDs included in context.
- Ticket automation: deterministic category/priority suggestions and explicit user confirmation, not autonomous external actions.
- Data: browser localStorage; seeded tickets and knowledge are fictional and editable. No shared database, external helpdesk, real authentication or production integration exists yet.
- Hosted preview: keyword retrieval with article text; clearly marked Demo mode. Real LLM mode runs through the local backend. No API key is embedded.
- Privacy: user issues and up to three matched articles are sent to the selected provider in live mode. Do not include actual credentials or confidential enterprise data.

## Demo flow for an interview
1. Open Overview; explain active tickets and incident categories.
2. Ask: "My VPN keeps disconnecting". Show retrieved KB-101 and response.
3. Create a ticket from chat. Show prefilled category and description, edit details and confirm.
4. Open ticket queue, assign a team, add an escalation note, and change status.
5. Add a new knowledge article and ask a related question; show retrieval changes.
6. Export CSV and review analytics.

## Code guide
- `dist/index.html`: application entry point.
- `dist/style.css`: responsive dashboard design.
- `dist/app.js`: rendering, tickets, knowledge, retrieval demo and API integration.
- `backend/main.py`: schemas, retrieval, LLM calls and safety prompt.
- `tests/test_retrieval.py`: retrieval checks.

Run tests after installing dependencies: `python -m unittest discover -s tests`.

## Next milestones
1. Add durable SQLite or PostgreSQL records and user authentication.
2. Replace lexical retrieval with real semantic embeddings and a vector index; compare retrieval precision.
3. Add a structured tool-calling agent (ticket suggestions, escalation) with approval and audit logs.
4. Build a test set of 30 IT questions; measure retrieval hit rate, answer grounding and safe escalation.
5. Add automated API/UI tests, rate limits, logging, authorization and production deployment.

This is a functional portfolio MVP, not a production enterprise service desk. Review AI output before following troubleshooting advice.

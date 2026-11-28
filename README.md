# Tizona FlowOps

A local, reproducible proof of concept for business inquiry automation. Independent portfolio project, not affiliated with REWORKIO. Built with AI-assisted development.

## Business problem and before/after
Before: a human reads each inquiry, determines intent, assigns a queue, drafts a sales acknowledgment and records the decision. After: an authenticated API validates events, classifies intent, routes uncertain cases to review, generates a fixed sales acknowledgment and stores an auditable result. No email is sent. Human review is a queue label, not a full reviewer interface.

## Quick start
Requires Python 3.11+.
```bash
python -m venv .venv
source .venv/bin/activate # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -q
python -m uvicorn app:app --reload
```
Open http://127.0.0.1:8000 for dashboard or /docs for API. Default key: local-demo (local use only). Set FLOWOPS_KEY to a random secret before any shared deployment. Set OPENAI_API_KEY in your environment to enable optional LLM classification, and optionally OPENAI_MODEL. Never commit credentials. Without an API key the deterministic rules engine runs for free.

Docker alternative: docker build -t flowops . then docker run --rm -p 127.0.0.1:8000:8000 flowops. Container data is ephemeral unless DB_PATH points to a mounted volume.

## Architecture
```mermaid
flowchart TD
 A[Authenticated webhook] --> B[Validate and check event ID]
 B --> C[Rules or optional LLM classification]
 C --> D{Confidence >= 0.8?}
 D -->|No or provider error| E[Review queue]
 D -->|Yes| F[Intent queue and sales draft]
 E --> G[SQLite audit record]
 F --> G
 G --> H[Metrics dashboard]
```

## Evidence and limitations
Run python benchmark.py to reproduce the synthetic evaluation. See benchmark-results.json for a local run. The small rule-based fixture has 9/10 correct routes, including a missed partnership inquiry. It is not an independent test set or a production accuracy estimate. Timing measures local processing only. No manual baseline has been measured, so no time-saving claim is made.

Seven automated tests cover routing, low confidence, duplicate delivery, conflicting IDs, authorization, invalid input and a simulated provider timeout. LLM confidence is self-reported, not calibrated; live OpenAI calls, Docker and hosted CI are not yet verified. Concurrent duplicate requests can repeat classification but only one record is persisted. No production CRM or email integration, retry queue, or human approval UI is included. Do not submit personal data to the demo. For production add TLS, access controls, rate limiting, data retention, pagination and monitored worker retries.

## API example
```bash
curl -X POST http://127.0.0.1:8000/inquiries -H 'X-API-Key: local-demo' -H 'Content-Type: application/json' -d '{"event_id":"demo-1","message":"Urgent quote please"}'
```
Replay the same event for the same stored result. Reusing its ID with different content returns HTTP 409. Provider failures route to review. See INTERVIEW.md for a walkthrough.

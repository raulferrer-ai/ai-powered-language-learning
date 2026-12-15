# Functional Prototype — B1 English Practice

**Status:** Local technical demonstrator, version 0.1  
**Last updated:** 15 December 2026

This prototype demonstrates one end-to-end vertical slice:

1. Request an exercise for a defined B1 learning objective.
2. Generate a candidate using either a deterministic local fixture or an optional OpenAI-compatible API.
3. Validate its schema and basic answer integrity.
4. Require an explicit human review decision.
5. Deliver the approved activity to a learner.
6. Check a selected option deterministically and return formative feedback.

It is a demonstrator of workflow and control boundaries, not a validated educational product.

## Requirements

- Python 3.11 or later.
- pip.
- An API key is not required for local demo mode.

## Run locally

From the repository root:

~~~bash
cd prototype
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
~~~

Open http://127.0.0.1:8000. Interactive API documentation is available at http://127.0.0.1:8000/docs.

On Windows PowerShell, activate the environment with:

~~~powershell
.venv\Scripts\Activate.ps1
~~~

## Optional AI provider

By default, the application uses DemoProvider, a deterministic local fixture. This makes the complete workflow reproducible and avoids requiring credentials.

To use the OpenAI-compatible adapter, set environment variables before starting the server:

~~~bash
export OPENAI_API_KEY="your-key"
export OPENAI_MODEL="gpt-4o-mini"
# Optional; defaults to the OpenAI Chat Completions endpoint:
export OPENAI_BASE_URL="https://api.openai.com/v1/chat/completions"
uvicorn app.main:app --reload
~~~

Never commit a real API key. The adapter sends the objective and generation constraints, not learner personal data. Model-generated content always enters the same candidate and human-review workflow. A successful API response is not evidence that the content is correct.

The optional provider makes billable API calls according to the provider account and model pricing. ChatGPT subscriptions do not include API credits by default.

## Run tests

From the prototype directory:

~~~bash
pytest -q
~~~

## API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/health | Health and provider mode |
| POST | /api/activities/generate | Generate and validate a candidate |
| GET | /api/activities/{id} | Retrieve a candidate and its state |
| POST | /api/activities/{id}/review | Approve or reject a candidate |
| POST | /api/activities/{id}/answer | Submit an answer to an approved activity |

Example generation request:

~~~json
{"objective_id":"EN-B1-PHRASAL-01"}
~~~

Review request:

~~~json
{"decision":"approve","note":"Reviewed for this local demonstration."}
~~~

Answer request:

~~~json
{"option_id":"A"}
~~~

## Architecture boundaries

- app/domain.py: immutable domain contracts and the objective catalogue.
- app/providers.py: provider protocol, deterministic fixture and OpenAI-compatible adapter.
- app/workflow.py: application workflow, validation, review gate and deterministic answer checking.
- app/main.py: HTTP interface.
- app/static/index.html: accessible browser demonstration.
- tests/: API and workflow tests.

The demo provider is intentionally deterministic. The OpenAI adapter is optional and replaceable. The model never approves its own output.

## Validation scope

Automated checks currently cover:
- Pydantic schema and field constraints.
- Objective ID consistency.
- Unique option IDs and option text.
- Exactly one accepted option.
- Answer key references an existing option.
- Learner delivery is blocked until a reviewer approves.

These checks do not establish linguistic naturalness, CEFR alignment, pedagogical value, absence of bias or learning efficacy. Those require expert review and empirical evaluation.

## Important limitations and safeguards

- Activities and attempts are stored in process memory and disappear when the server restarts.
- No authentication, authorisation, institution tenancy or production database is implemented.
- The review endpoint simulates a reviewer decision and is not protected by a real reviewer identity.
- Do not expose this prototype to the public internet.
- Do not use real learner data or involve minors in testing this prototype.
- The deterministic demo fixture is illustrative, not editorially approved.
- A model-generated answer key is not ground truth. Human reviewers must check the item before approval.
- The optional API integration has not been evaluated for production privacy, residency, security, cost or reliability.

## Next engineering increments

1. Add authenticated reviewer and learner roles.
2. Persist activities and audit events in a database.
3. Introduce a versioned JSON Schema and independent linguistic benchmark.
4. Add reviewer UI with evidence and rubric fields.
5. Add content issue reporting and withdrawal.
6. Add rate limits, privacy controls, deployment configuration and CI.

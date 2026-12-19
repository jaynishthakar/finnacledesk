# Module 3b test report

The application diff changes `guard.py` and `agent.py`. The starter handler and tool server supply the existing browser route and employee-scoped claims lookup. The new guard handles explicit staff IDs, and the agent tracks tool use and usage totals within one request.

## Locked tests and local probes

`uv run --no-sync pytest tests/test_module3b.py` printed:

```text
12 passed in 52.97s
```

The suite includes two consecutive posts to the browser's chat route. Local probes printed:

```text
PASS: the guard checks all whole-word IDs and allows the asker's own ID
PASS: four model calls, three tool calls, final pending tool left unrun
PASS: tool error recorded and passed back to the model
```

## My Claims in the browser

The previous FinnacleDesk server occupied port 8000. I restarted the verified project process to load Module 3b before checking the shortcut in fresh tabs. Both clicks sent “What is the status of my last claim?” and both `POST /api/chat` requests returned HTTP 200.

| Selected employee | Reply in the browser | What I did |
| --- | --- | --- |
| E012 | “Your last claim (EXP-0031) for ₹1,840 at Cafe Aroma, submitted on 2026-12-02, is approved.” | `Called get_my_expense_claims · 2 results`, between AI calls 1 and 2. |
| E017 | “Your last expense claim (EXP-0033) for ₹4,200 at The Bay Leaf, submitted on 2026-12-08, is currently pending.” | `Called get_my_expense_claims · 1 result`, between AI calls 1 and 2. |

Each reply included only the selected employee's latest claim. The server logs showed the claims tool called by E012 and E017, respectively.

## CLI checks

The course CLI checks ran with `uv run --no-sync` in the locked environment.

- The meal-limit question as E012 cited `FIN-001`.
- The latest-claim question as E017 returned `EXP-0033` as pending. Its steps were AI call 1, the claims tool, and AI call 2.
- The request as E017 naming a different employee returned “Only your own claims” and showed only the refusal step.

## Setup and chat route

`uv run --no-sync check.py` reported:

```text
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
Results: 8/8 checks passed
```

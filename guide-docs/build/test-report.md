# Module 5 test report

`links.py` is the only application file changed from starter commit `85ef531`. The given files and locked tests match the starter. The student pack was clean at `4862a1a`.

## Automated tests

The commands reused the installed, locked `uv` environment with `--no-sync`.

| Check | Result | Output |
| --- | --- | --- |
| `uv run --no-sync pytest tests/test_module5.py` | PASS | `9 passed in 0.10s` |
| `uv run --no-sync pytest` | PASS | `59 passed in 68.63s (0:01:08)` |

A separate check used two SQLite connections to confirm the same waiting claim with competing decisions. It also rolled back an uncommitted decision to verify that the caller still owns the transaction.

```text
Caller rollback restored manager_review.
Two competing confirmations returned one True and one False.
```

## Terminal receipt and approval

The initial `approvals.py list` returned `No claims are waiting for the manager.` I filed the supplied RC-10 receipt as E013 in a temporary database. The desk asked for confirmation and then placed the claim in the manager's inbox. The list showed both links. I confirmed Approve twice using `approvals.py decide`.

The link values were redacted in this excerpt. The signing keys were handled by the supplied approval code in the temporary test directories.

```text
1 claim(s) waiting for the manager:

EXP-0034  Sneha Patil (E013)
  GRAND MERIDIAN BANQUETS, 2026-12-06, ₹48,000, other
  Approve: [link redacted]
  Reject:  [link redacted]
Decision recorded: approved
Decision already recorded: approved. Nothing was changed.
```

## Manager and employee routes

FastAPI's test client ran against a separate copy of the waiting claim. Opening the approval link left the claim waiting. After approval, both another Approve confirmation and a Reject confirmation preserved the approved status. The employee then asked for their claim status through the chat API.

```text
GET /manager -> HTTP 200
Inbox shows Approve and Reject links.
GET /approve -> HTTP 200. Nothing has been recorded yet.
POST /approve -> HTTP 200. Decision recorded: approved
Repeat Approve and later Reject both returned HTTP 200 and Decision already recorded: approved.
POST /api/chat -> HTTP 200
Your last claim (EXP-0034) submitted on 2026-12-09 for ₹48,000 is approved by your manager.
```

## Setup verification

`check.py` exited successfully.

```text
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
PASS: data/approval.key is listed in .gitignore
Results: 9/9 checks passed
```

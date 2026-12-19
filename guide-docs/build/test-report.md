# Module 4 test report

`claim_rules.py` is the only application file changed from starter commit `e5e9bc9`. `decide_claim()` uses the supplied amount, grade limit, course date, and earlier claims to explain each decision. The locked tests match the starter. The student pack was clean at `4862a1a`.

The checks reused the installed, locked `uv` environment with `--no-sync`. For receipt checks, each entry point used its own temporary claims database seeded from the starter data. RC-01 remains available for the student's browser checks.

## Automated tests

| Check | Result | Output |
| --- | --- | --- |
| `uv run --no-sync pytest tests/test_module4.py` | PASS | `11 passed in 0.07s` |
| `uv run --no-sync pytest` | PASS | `43 passed in 64.88s (0:01:04)` |

## Receipt as E012

The terminal commands `ask.py --receipt receipts/RC-14.png --as E012` and `ask.py "Yes, file it" --as E012` both passed. The upload returned “Please confirm these values. Choose **Yes, file it** to file the claim, or **Cancel**.” The confirmation printed the following output.

```text
**Approved automatically (AUTO-001).** Claim EXP-0034 is filed: UDUPI CORNER, 2026-12-08, ₹1,800.
- FIN-001 Meal limit: passed (₹1,800 compared with the grade 3 limit of ₹2,500)
- FIN-003 Submission deadline: passed (Days since the expense (1) compared with the 30-day deadline)
- FIN-008 Duplicate claim: passed (No earlier claim matches UDUPI CORNER on 2026-12-08)
Gemini calls on confirmation = 0
```

The same receipt passed through the browser's `POST /api/chat` route using FastAPI's test client. The test verified that the upload left the filed claims unchanged and that confirmation stored exactly one approved claim and cleared the waiting receipt.

```text
POST /api/chat receipt upload -> HTTP 200
Receipt waiting. Filed claims unchanged.
POST /api/chat confirmation -> HTTP 200
Gemini calls on confirmation = 0
Stored claim EXP-0034 as approved (AUTO-001).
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
Results: 8/8 checks passed
```

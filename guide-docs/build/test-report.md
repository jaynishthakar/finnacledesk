# Module 1 test report — 2026-12-18T12:33:05Z

## 1. `uv run pytest tests/test_module1.py`

```
============================= test session starts =============================
platform win32 -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\jayni\Workspaces\FinnacleDesk
configfile: pyproject.toml
plugins: anyio-4.16.0, langsmith-0.15.1
tests\test_module1.py ......s                                            [100%]
======================== 6 passed, 1 skipped in 4.64s =========================
```

6 passed, 1 skipped (the live test, which requires `RUN_LIVE=1`).

## 2. `uv run ask.py "What is FinnacleDesk?" --as E012`

```json
{
  "reply": "I am FinnacleDesk, the FinWorks employee service desk assistant. I'm here to help you with HR, IT, and internal support questions. How can I assist you today?",
  "steps": [
    {
      "kind": "ai",
      "title": "Asked Gemini",
      "seconds": 2.95,
      "tokens": 82
    }
  ],
  "usage": {
    "ai_calls": 1,
    "input_tokens": 44,
    "output_tokens": 38,
    "total_tokens": 82,
    "seconds": 2.95
  }
}
```

Real token counts: 44 input, 38 output, 82 total — all above zero.

## 3. `uv run check.py`

```
============================================================
FinnacleDesk Module 1 - Setup Verification
============================================================
PASS: All .env settings have values

PASS: GET / returns the chat page

PASS: GET /api/employees returns staff list

PASS: POST /api/chat returns reply, steps, usage

PASS: Gemini answers test question

PASS: LangSmith tracing is configured

PASS: handle() returns a reply

============================================================
Results: 7/7 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```

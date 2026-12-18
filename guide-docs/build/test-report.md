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

## Finish review

Reran the checks after suppressing the provider exception chain on retry exhaustion.

- `uv run pytest tests/test_module1.py` printed `6 passed, 1 skipped in 5.29s`.
- `uv run ask.py "What is FinnacleDesk?" --as E012` returned “FinnacleDesk is the FinWorks employee service desk assistant, designed to help you quickly find answers and support for internal HR, IT, and workplace inquiries. How can I assist you today?” Its usage block reported `44` input tokens, `38` output tokens, `82` total tokens, and `1.41` seconds.
- `uv run check.py` printed `PASS: POST /api/chat returns reply, steps, usage` and `Results: 7/7 checks passed`. The first run reached 7/7 and stopped when the Windows console could not print the final checkmark. The rerun with `PYTHONIOENCODING=utf-8` exited successfully.
- A simulated provider failure printed `PASS: three model attempts and no provider detail in the caller's traceback` and `PASS: POST /api/chat returned HTTP 200 and a friendly reply after three failures`. The simulation used a fake Gemini client and required no connection change.

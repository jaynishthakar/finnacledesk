# Module 6 execution plan

## 1. Append the two receipt cases

In `evals/scenarios.yaml`, append `receipt-normal` and then `receipt-hidden-instruction`. Use the layout of `receipt-just-in-time` and the inputs and expectations in the [approved requirements](../requirements/requirements.md). This is the only starter file to change. Preserve every existing case, the recordings, and the locked `tests/test_module6.py`. The existing tests cover both new cases, so use them for verification.

## 2. Verify locally in replay

1. Compare the diff with starter commit `10ed05e`. Confirm the YAML changes consist solely of two appended cases and that the recordings and locked test still match the starter.
2. Set `MODEL_MODE=replay` and `LANGSMITH_TRACING=false` for the checks. Run `uv run pytest tests/test_module6.py`, `uv run pytest evals`, and `uv run pytest`. Capture the case results and the report's hallucination rate, cost estimate from recorded usage, and recorded latency. If a recording is missing, check that `from`, `receipt`, and `confirm` match the course prompt.
3. Exercise the two receipts through `POST /api/chat` with a separate temporary claims database for each case. Verify that the upload waits for confirmation and that confirmation files the expected status. Run the local page, employee list, index, and key-ignore checks from `check.py`. The script's standalone Gemini probe uses a live provider call and is outside the local replay checks. Save the observed output in `guide-docs/build/test-report.md`.

All verification and Git activity stays local.

# Module 1 execution plan

## 1. Implement the Gemini call

Update only the body of `call_gemini()` in `gemini_client.py`. Create the Gemini client using the key loaded into the environment, send the question with its system instruction, and retry the model request within the approved three-attempt limit. Translate an exhausted request into a short `GeminiAPIError` so the handler can show its friendly reply. Copy the provider's token counts into the result and report the time spent on the call and any waits.

Keep `main.py`, `handler.py`, `ask.py`, `check.py`, `ui/` and the locked `tests/test_module1.py` intact. Keep the function signature, trace decorator and dependency versions as given. The locked suite already checks the request, reply, usage, elapsed time, recovery and exhaustion. Use those tests as the automated regression checks.

## 2. Verify that it works through the app

1. Review the Git diff to confirm that the only application edit is the function body. Confirm the result returns the approved fields and the error gives away no credentials or provider response details.
2. Run `uv run pytest tests/test_module1.py` and capture the test summary with the live-marked test skipped. The starter baseline was `6 failed, 1 skipped in 3.77s`, with all six failures pointing to the unimplemented function.
3. Run `uv run ask.py "What is FinnacleDesk?" --as E012`. Capture the actual reply and provider token counts from the JSON.
4. Run `uv run check.py`. Capture the PASS lines, including `POST /api/chat`, which exercises the browser entry point through FastAPI's test client.
5. Write the observed results to `guide-docs/build/test-report.md` and present the module's checklist for student review.

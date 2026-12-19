# Module 3b execution plan

## 1. Implement the guard and the agent

Limit application edits to `guard.py` and `agent.py`. Complete `refusal_for()` first so the given handler can stop an explicit reference to another employee's staff ID before any model or tool call. Then complete `answer()` with LangGraph model and tool nodes. The model node records each call, and the routing edge checks the four-call limit before sending work to the tool node. Return the reply, usage, tool results, and steps in order for the browser.

Use the supplied handler, model helpers, MCP runtime, tool server, and browser UI as given. Keep `tests/test_module3b.py` and `langgraph==1.2.16` intact. Keep agent state within a single request. Conversation memory, follow-up questions, and a tool allow-list are beyond this exercise.

## 2. Verify the browser path and the guardrails

1. Review the diff against starter commit `5b727f7` and run `uv run pytest tests/test_module3b.py`. The starter reported 12 failures. The locked tests cover refusal, allowed requests, chronological steps, token totals, and two consecutive chat requests. Use a local probe to confirm that a tool requested on the fourth model call is left unrun.
2. Send **My Claims** questions through `POST /api/chat` as E012 and E017. Confirm each request calls the claims tool and each answer uses only the selected employee's claims. Verify that the latest-claim answer as E017 identifies `EXP-0033`.
3. Run the course's CLI checks. Confirm that the meal-limit answer as E012 cites `FIN-001`, the latest-claim answer as E017 mentions only `EXP-0033`, and the request naming another employee returns only a refusal step with zero model and tool calls.
4. Run `uv run check.py` and capture each PASS line. Record the observed outputs and the My Claims route evidence in `guide-docs/build/test-report.md`.

# Module 3b code generation plan

## Implement the guard and the agent

- [x] In `guard.py`, complete `refusal_for()` using a whole-word staff ID pattern that matches E or e followed by three or four digits. Compare every match to the asker's ID without regard to case. When any differs, return title “Only your own claims” and reason “You can only see your own expense claims. Other employees' claims are private.” Otherwise return `None`. The given handler runs the guard before any model or tool call.
- [x] In `agent.py`, define the per-request state for a LangGraph `StateGraph`, with a model node, a tool node, and a routing edge. Initialize the messages with the user's question. Keep the pending tool requests, reply, call count, three token totals, chronological steps, and tool results in state. List the tools once through the supplied `list_tools()` helper.
- [x] In the model node, use the given `call_model()` to get the next response and keep its original Gemini `Content` intact. Record the pending tool requests, increment the call count, add the reported token counts, and append an `ai_step()` entry. Save the model's text as the final reply when it asks for no tools.
- [x] After the model node, route to the tool node only when tools are pending and the call count is below `MAX_AI_CALLS` (four). Otherwise end the graph. Only nodes update state. If the fourth call requests tools without giving an answer, return an empty reply so the given handler supplies its fallback.
- [x] In the tool node, use the given `call_tool()` for each requested tool, supplying the current asker's ID separately from the tool arguments. Record each call with `tool_step()`. Keep successful results in the handler's expected format. Feed both results and tool errors back through `tool_reply()`, then return to the model node.
- [x] Return the reply, ordered steps, AI call count, token totals, and tool results from the completed state. Keep all application edits in `guard.py` and `agent.py`. Keep `langgraph==1.2.16` and the starter helpers and tests.

## Verify the result

- [x] Review the diff against starter commit `5b727f7`. Run `uv run pytest tests/test_module3b.py` and capture the summary. Use a local probe to verify that a tool requested on the fourth model call stays unrun.
- [x] Exercise `POST /api/chat` for **My Claims** as E012 and E017. Check the claims tool step and the ownership of returned claim IDs. Confirm E017's latest-claim answer mentions only `EXP-0033`.
- [x] Run the three course CLI checks for the meal limit, the asker's latest claim, and a request naming another employee. Verify the `FIN-001` citation, `EXP-0033` claim, and refusal with zero model and tool calls, respectively.
- [x] Run `uv run check.py` and record observed test and route outputs in `guide-docs/build/test-report.md`.

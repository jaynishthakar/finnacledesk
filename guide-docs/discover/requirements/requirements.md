# Module 3b requirements

**My Claims** in browser chat should answer from the selected employee's claim records. Complete `guard.refusal_for()` and `agent.answer()` using the supplied handler, model helpers, and MCP tools.

| Requirement | How to verify it |
| --- | --- |
| **Refuse another employee's ID.** Match whole-word staff IDs with E or e followed by three or four digits. Compare all matches with the asker's ID, ignoring case. If any differs, refuse before any model or tool call. Use title “Only your own claims” and reason “You can only see your own expense claims. Other employees' claims are private.” | The locked tests exercise both letter cases and check for zero model calls and only a refusal step. |
| **Allow ordinary requests.** Pass requests that contain only the asker's own ID or contain no staff ID. | The locked tests cover both cases and lowercase own IDs. |
| **Use tools within four model calls.** Use model and tool nodes in a LangGraph `StateGraph`. Run requested tools only if the model-call count is below four, then return their results to the model. End on an answer or after four calls. The existing handler supplies the fallback when the reply is empty. | The locked tests exercise a claims lookup and a model that keeps requesting tools. Check that a fourth-call request does not trigger a tool run. |
| **Preserve the request state and trace.** Nodes update the current messages, reply, token totals, tool results, and chronological steps. The edge only chooses the next node. Record tool errors in the trace and pass them to the model through the supplied helpers. | The locked tests verify model → tool → model order, summed usage, and consecutive chat requests. |

Verify **My Claims** through `POST /api/chat` for E012 and E017, checking that each answer uses only that employee's claims. E017's latest claim is EXP-0033. Confirm the E012 meal-limit answer still cites FIN-001 and `uv run check.py` passes. Keep the locked tests and `langgraph==1.2.16`.

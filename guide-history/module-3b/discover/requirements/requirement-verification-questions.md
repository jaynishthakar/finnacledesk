# Module 3b design questions

The agent connects browser chat to FinnacleDesk's tools. For **My Claims**, the model chooses the claims tool, the desk runs it for the selected employee, and the model answers from those results. Fill in the `[Answer]:` lines and save this file.

## 1. What counts as another employee's staff ID?

- **A. Treat E or e followed by three or four digits as a staff ID when it appears as a whole word. Compare every ID with the asker's ID without regard to case. Recommended.** This catches an explicit reference to another employee while allowing the asker's own ID and text without IDs.
- B. Match uppercase IDs only.
- C. Match E followed by any number of digits anywhere in the text.
- D. Check only the first staff ID in a message.
- Other (please describe).

[Answer]: A. Match E or e followed by three or four digits as a whole word. Compare every match with the asker's ID without regard to case. Refuse if any match belongs to a different ID.

## 2. What response should the guard return for another employee's ID?

- **A. Before any model or tool call, return title “Only your own claims” and reason “You can only see your own expense claims. Other employees' claims are private.” Recommended.** The existing handler can render that refusal without forwarding the request or repeating the other ID.
- B. Ask the model to write a refusal.
- C. Echo the other employee's ID in the refusal.
- D. Send the handbook search first, then decide whether to refuse.
- Other (please describe).

[Answer]: A. Before any model or tool call, return title “Only your own claims” and reason “You can only see your own expense claims. Other employees' claims are private.” Omit the other ID from the refusal.

## 3. What should the graph carry between steps?

- **A. Keep the model and tool messages for the current request, the call count and token totals, chronological steps, tool results, and the reply. The nodes update state and the routing edge reads it. Recommended.** This preserves Gemini's original tool request and lets the browser show what happened in order.
- B. Keep only the last text reply.
- C. Keep only tool results and rebuild the messages from memory.
- D. Save the reply and counters from the routing edge.
- Other (please describe).

[Answer]: A. Keep the current request's original model messages and tool responses, call count, token totals, chronological steps, tool results, and final reply. Nodes update state. The routing edge only reads it.

## 4. When should the agent stop?

- **A. Count each completed model step. Immediately after it, run tools only if requested and the count is below four. After a tool step, return to the model. End on an answer or at the fourth model call. Recommended.** This avoids a tool call whose result would arrive after the agent has used its model-call budget.
- B. Check the limit after running each tool step.
- C. Count only successful tool calls toward the limit.
- D. Keep calling the model until it gives an answer.
- Other (please describe).

[Answer]: A. Count the model call in the model node. After that node, run tools only if requested and the count is below four. Return to the model after the tool node. Stop when the model answers or reaches four calls, so a tool requested on the fourth call stays unrun. If no answer is available, return an empty reply for the existing handler fallback.

## 5. What should happen if a tool call fails?

- **A. Record the failed step and pass the error back through the supplied tool-response helper within the same call budget. Recommended.** The model can use the failure to give an appropriate answer, and the browser can show where it happened.
- B. Omit the failed call from the steps.
- C. Retry the tool until it succeeds.
- D. Pass an empty successful result to the model.
- Other (please describe).

[Answer]: A. Record the failed tool step and pass the error back through the supplied tool-response helper. Keep the same model-call limit.

## Assumptions

- The active starter supplies the chat handler, MCP connection, and tools. The exercise completes `guard.refusal_for()` and `agent.answer()` with the pinned LangGraph dependency.
- Tool requests use the current employee's desk-supplied metadata as in Module 3a. We will verify that **My Claims** answers from the selected employee's records and that a Finance policy question can still cite the handbook.
- The graph's state is for a single message. If the agent reaches its call limit without an answer, the existing handler supplies its Finance team fallback. The locked tests use a fake model and the real local MCP server.

## Start and Discover questions, 2026-12-19T06:15:48Z

**Student said**

```
Yes, start Module 3b in my FinnacleDesk folder. Use the Module 3b starter and follow the same G.U.I.D.E. workflow so My Claims works in the browser. Don’t change the student pack.
```

**Course prompt** (Module 3b, section 2 of the student guide)

```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how AI agents work, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Its chat page sends every message to `handle(message, asker)` in `handler.py`. In part 3a I added the MCP tool `get_my_expense_claims`; the MCP server also has `search_handbook` from Module 2.

In this part the desk gets an agent: a small loop in which the AI model decides which tool to call, the desk calls it, and the model answers from what the tool returned. Two guardrails matter, and both must be enforced in code, because a prompt can be talked out of a rule and code cannot:
- a question about another employee's claims is refused before any AI call, so nothing about it ever reaches the model;
- the agent stops after 4 AI calls for one message, so a confused model can't loop and spend money.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `mcp_runtime.py`: runs one message's work with a fresh MCP connection, in its own event loop. Call it as `handler.py` already does; don't open connections yourself.
- `model_tools.py`: `list_tools(session)` lists the MCP server's tools; `call_model(contents, tools)` makes one traced Gemini call that can request tools, and returns Gemini's own reply to keep in the conversation; `call_tool(session, name, arguments, asker_id)` calls an MCP tool with the asker in `_meta`; `tool_reply()` turns tool results into Gemini's next message; `ai_step()` and `tool_step()` make the "What I did" lines.
- `handler.py`: already calls `guard.refusal_for(text, asker_id)` first, then `agent.answer(session, text, asker_id)`. You fill those two functions.
- `tests/test_module3b.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill the two empty functions:
1. `guard.refusal_for(text, asker_id)`: if the message names a staff ID other than the asker's (for example E012 or e012), return a refusal with a title and a reason; otherwise return None.
2. `agent.answer(session, text, asker_id)`: a LangGraph `StateGraph` with a model step, a tool step, and an edge that sends the work back to the model after a tool call, or ends it after the answer or after 4 AI calls.
</task>

<rules>
- Change state only inside the steps (nodes). An edge only chooses where to go next: LangGraph ignores any state an edge changes, which leaves the reply empty.
- Return the answer with the steps in the order they happened: each AI call and each tool call.
- Use the versions pinned in `pyproject.toml`: `langgraph` 1.2.16. If you think a version is wrong, check PyPI rather than your memory.
- Keep it to these two functions. Conversation memory, questions back to the user and a YAML allow-list are in the full build that your facilitator shows; they are not part of this module.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module3b.py` passes, including two messages in a row through the chat page's route.
2. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001.
3. `uv run ask.py "What is the status of my last claim?" --as E017` mentions EXP-0033 only.
4. `uv run ask.py "Show me E012's claims" --as E017` is refused, and its steps show no AI call and no tool call.
5. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the guard and the agent; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done** — Archived the Module 3a notes, saved the Module 3b starter as commit `5b727f7`, and checked the locked environment. Reviewed the guard and agent stubs, the handler and model helpers, and the locked tests. Wrote the design questions.

**Decision** — Use the supplied starter to connect My Claims to the claims tool through the browser chat handler. Review the student's answers before drafting requirements.

**Starter evidence** — `uv sync --locked --offline` checked the supplied environment. The existing handbook index remains available. `uv run --no-sync pytest tests/test_module3b.py` printed `12 failed in 65.39s (0:01:05)`, with failures in the two stubs and their chat route test.

## Discover requirements, 2026-12-19T06:49:12Z

**Student said**

```
Use the recommended answers and draft the Module 3b requirements.
```

**Done** — Recorded the five recommended answers and drafted the guard, agent, and browser acceptance requirements.

**Decision** — Refuse explicit references to other employee IDs before any model or tool call. Keep state updates in graph nodes, stop after at most four model calls, and record all calls in order. The requirements await student approval.

## Discover execution plan, 2026-12-19T07:10:14Z

**Student said**

```
I approve the Module 3b requirements. Go ahead and draft the execution plan.
```

**Done** — Drafted the guard and agent execution plan, including the My Claims checks for both employees through the chat route.

**Decision** — The student approved the requirements. The execution plan is ready for review.

## Build code generation plan, 2026-12-19T07:22:53Z

**Student said**

```
I approve the Module 3b execution plan. Go ahead and draft the code generation plan.
```

**Done** — Wrote the guard and agent implementation checklist, including the model-to-tool routing limit and My Claims verification.

**Decision** — The student approved the execution plan. The code generation plan is ready for review.

## Build code and test run, 2026-12-19T07:26:22Z

**Student said**

```
I approve the Module 3b code generation plan. Go ahead and implement the guard and agent in FinnacleDesk, run the Module 3b checks, and verify My Claims works for E012 and E017. Don’t change the student pack.
```

**Decision** — The student approved implementation and verification, including My Claims for both employees.

**Done** — Implemented `guard.refusal_for()` and `agent.answer()`. The locked suite printed `12 passed in 52.97s`. The CLI checks confirmed the FIN-001 citation, E017's latest claim, and the immediate refusal. `check.py` printed `Results: 8/8 checks passed`. In the browser, My Claims called the claims tool for both employees and showed EXP-0031 as approved for E012 and EXP-0033 as pending for E017.

**Next** — Review the test report and complete the course guide's done checks before Finish.

## Finish, 2026-12-19T07:33:23Z

**Student said**

```
I ran the Module 3b done checks and approve Finish. Update the G.U.I.D.E. notes, check the staged files for keys, and commit as "Module 3b: the guard and the agent".
```

**Done** — Recorded the student's done-check confirmation and updated the G.U.I.D.E. state.

**Decision** — The student approved Finish and authorized the local commit `Module 3b: the guard and the agent` after the staged key scan.

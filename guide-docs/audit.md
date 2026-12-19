## Start and Discover questions, 2026-12-18T10:47:20Z

**Student said**

```
Start Module 3a in my FinnacleDesk folder. Use the Module 3a starter, follow the same G.U.I.D.E. workflow, and explain what we’re building. Don’t change the student pack.
```

**Course prompt** (Module 3a, section 2 of the student guide)

```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how AI agents use tools, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Its chat page sends every message to `handle(message, asker)` in `handler.py`. Modules 1 and 2 already work: the desk answers Finance rule questions from the handbook and cites the rule ID.

In this module the desk gets its first tool for private data: an employee's own expense claims. A bank or a finance team cares about one thing above all here: an employee must never see someone else's claims, however the question is worded. That is why the tool must learn who is asking from the system, never from the AI model, which only writes the tool's arguments.

This is part 3a. Part 3b, later, builds the agent that decides when to call this tool. Until then the chat page can't use this tool, so check it with the commands in the success criteria, not in the chat page.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `finnacle_mcp_server/server.py`: an MCP server built with FastMCP. Its `search_handbook` tool is the pattern to follow: how a tool is declared, how its description is written, and how it reads who is asking.
- `mcp_runtime.py`: opens a fresh connection to the MCP server for each message and passes who is asking in the request's `_meta`. You don't need to change it.
- `tests/test_module3a.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
- `data/expense_claims.csv` and `data/employees.csv`: synthetic claims and staff.
</given>

<task>
Add one tool to `finnacle_mcp_server/server.py`: `get_my_expense_claims`. It returns the claims of the employee who is asking, newest first, as JSON.
</task>

<rules>
- Read the asker inside the tool with `getattr(ctx.request_context.meta, "asker_id", None)`. The meta is an object, not a dictionary. If there is no asker, raise an error that says so.
- Give the tool no inputs at all, so the model has no way to name an employee. Check that with a Pydantic model that accepts no fields.
- Write the tool's description for the AI model: what it returns, each field and its format (dates as YYYY-MM-DD, amounts in rupees), and that it takes no input.
- Log to standard error only. The MCP server talks to the desk over standard output, so a single print breaks the connection.
- Use the library versions already pinned in `pyproject.toml`: `mcp` 1.30.0. If you think a version is wrong, check PyPI rather than your memory, because these versions are newer than most training data.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module3a.py` passes.
2. `uv run tools_check.py --as E017` lists EXP-0033 and no claim of any other employee.
3. `uv run tools_check.py --as E012` lists only E012's claims.
4. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the tool; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done** — Archived the Module 2 notes, saved the Module 3a starter as commit `94cba2b`, and installed the locked environment. Reviewed the claims CSV, the given MCP server and runtime, the locked tests and the classroom checklist. Wrote the design questions.

**Decision** — Use the installed course snapshot and review the student's answers before drafting requirements.

**Starter evidence** — `uv sync --locked` installed `mcp==1.30.0`. `uv run build_index.py` printed `Rules indexed: 12`. `uv run --no-sync pytest tests/test_module3a.py` reported `7 failed in 76.37s (0:01:16)`. The server listed only `search_handbook` and returned `Unknown tool: get_my_expense_claims` for claims requests.

## Discover requirements, 2026-12-18T11:07:50Z

**Student said**

```
Use the recommended answers and draft the Module 3a requirements.
```

**Done** — Recorded all five recommended answers and drafted the tool requirements and verification checks.

**Decision** — Use desk-supplied metadata and zero model-facing arguments. Read the CSV per lookup, scope rows to the asker, and return all fields in expense-date order. The requirements await student approval.

## Discover execution plan, 2026-12-19T05:00:14Z

**Student said** “approved draft the execution plan ”

**Done** — Drafted the claims tool execution plan and its verification sequence.

**Decision** — The student approved the Module 3a requirements. The execution plan is ready for review.

## Build code generation plan, 2026-12-19T05:04:26Z

**Student said**

```
I approve the Module 3a execution plan. Go ahead and draft the code generation plan.
```

**Done** — Wrote the implementation checklist for registering the tool, validating its input, selecting the asker's records and verifying the response.

**Decision** — The student approved the execution plan. The code generation plan is ready for review.

## Build code and test run, 2026-12-19T05:10:22Z

**Student said**

```
I approve the Module 3a code generation plan. Go ahead and implement the claims tool in FinnacleDesk and run the Module 3a checks.
```

**Decision** — The student approved the code generation plan and authorized implementation and verification.

**Done** — Implemented and verified `get_my_expense_claims`. The locked suite printed `7 passed in 76.75s (0:01:16)`. The tool returned only EXP-0033 for E017 and EXP-0031 followed by EXP-0027 for E012. The unknown employee returned zero claims, the extra-argument probe was rejected, and `check.py` printed `Results: 8/8 checks passed`.

**Next** — Review the test report and complete the course guide's terminal checks before Finish.

## Finish, 2026-12-19T05:23:28Z

**Student said**

```
I ran the Module 3a terminal checks and approve Finish. Update the G.U.I.D.E. notes, check the staged files for keys, and commit as "Module 3a: the claims tool".
```

**Done** — Recorded the student's terminal-check confirmation and updated the G.U.I.D.E. state.

**Decision** — The student approved Finish and authorized the local commit `Module 3a: the claims tool` after the staged key scan.

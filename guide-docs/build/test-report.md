# Module 3a test report

`finnacle_mcp_server/server.py` was the only application file changed. The new tool uses the desk-supplied `asker_id` to filter the course CSV. It returns the matching rows newest first and rejects extra tool arguments before dispatch.

## Locked tests

`uv run --no-sync pytest tests/test_module3a.py` printed the result below.

```text
7 passed in 76.75s (0:01:16)
```

The suite checks registration, the empty input schema, employee scoping and sort order, the returned fields, a missing asker, and an unknown employee.

## Terminal tool checks

The checks used the existing locked environment with `uv run --no-sync`.

| Command | Output | Claim IDs in order |
| --- | --- | --- |
| `tools_check.py --as E017` | `Claims for E017: 1` | `EXP-0033` |
| `tools_check.py --as E012` | `Claims for E012: 2` | `EXP-0031`, `EXP-0027` |
| `tools_check.py --as E999` | `Claims for E999: 0` | `[]` |

Both populated results contained only rows for their respective asker. The comparisons against the CSV verified all nine fields and both ISO dates. For example, E017's pending claim returned `"amount": 4200` and `"decided_by": ""`.

The separate argument-validation probe printed:

```text
PASS: MCP rejected an extra argument and returned no claim data
```

## Setup and chat route

`uv run --no-sync check.py` passed all checks.

```text
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
Results: 8/8 checks passed
```

The route check verified the existing desk. The terminal checks exercised the new claims tool directly through MCP. Module 3b connects the tool to the chat agent.

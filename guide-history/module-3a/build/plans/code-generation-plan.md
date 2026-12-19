# Module 3a code generation plan

## Implement the claims tool

- [x] In `finnacle_mcp_server/server.py`, register `get_my_expense_claims` with only an injected `Context` parameter. Define a zero-field Pydantic model with `extra="forbid"`. Validate the actual argument object for this tool in the server's `call_tool` hook before dispatching it through FastMCP. The advertised tool schema has no input fields.
- [x] Use `asker_id_from(ctx)`, which reads `getattr(ctx.request_context.meta, "asker_id", None)`. If the ID is missing, raise an error such as “No asker_id in request metadata” before opening the CSV. Use that ID alone to select claims.
- [x] Resolve `data/expense_claims.csv` relative to the project directory. Read it with `csv.DictReader` on each valid call, keep rows with the matching `employee_id`, and sort by `expense_date` descending. Preserve all fields and convert `amount` to a whole-rupee JSON number. Keep an empty `decided_by` as an empty string. Serialize the list as JSON, including `[]` when no claims match.
- [x] Write the tool description to say it takes zero inputs and returns a JSON list. Describe `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount`, `status`, `decided_by`, and `submitted_on`. Specify YYYY-MM-DD for both dates, whole rupees for amounts, and what an empty `decided_by` means.
- [x] Use the existing server logger for diagnostics. The server entry point sends logs to standard error and reserves standard output for MCP messages. Keep `mcp==1.30.0` and its lock file.

## Verify the result

- [x] Review the diff against starter commit `94cba2b` for the single application file and preserved starter wiring. Run `uv run pytest tests/test_module3a.py` and capture the actual summary. Use a local MCP probe to confirm the tool rejects a call that supplies an argument and returns no claims for that call.
- [x] Run `uv run tools_check.py --as E017` and verify the only result is `EXP-0033` for E017. Run `uv run tools_check.py --as E012` and verify the results are `EXP-0031` followed by `EXP-0027`, both for E012. Check returned fields and formats against the course CSV.
- [x] Run `uv run check.py` and capture the PASS lines, including the existing chat route. Record the observed terminal and setup results in `guide-docs/build/test-report.md`.

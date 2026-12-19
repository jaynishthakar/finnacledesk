# Module 3a execution plan

## 1. Add the claims tool

Limit application edits to `finnacle_mcp_server/server.py`. Add `get_my_expense_claims`, its zero-field Pydantic input model, and any imports it needs. The tool reads the desk-supplied asker ID from request metadata, checks that the ID is present, and reads the claims CSV on each valid request. It filters by employee ID and returns the matching records as JSON in descending expense-date order. The tool description documents all nine fields and their formats.

Keep the existing handbook tool, MCP runtime, CLI, handler, server entry point, dependency pins, and locked `tests/test_module3a.py` intact. Use the locked tests for regression coverage. Keep server logging on standard error so standard output remains available for MCP protocol messages.

## 2. Verify the registered tool and desk

1. Review the diff against starter commit `94cba2b` to confirm the application edit scope. Verify the model sees zero arguments and the tool uses only the desk's metadata ID to filter records.
2. Run `uv run pytest tests/test_module3a.py` and capture the summary. The starter produced seven failures because the claims tool was absent. The locked suite checks registration, input schema, employee scoping, sorting, record fields, missing identity, and an ID with no claims.
3. Run `uv run tools_check.py --as E017` and verify the sole result is `EXP-0033` for E017. Run `uv run tools_check.py --as E012` and verify the only results are `EXP-0031` followed by `EXP-0027`, both for E012. Check the output field names, dates and whole-rupee amounts against the CSV.
4. Run `uv run check.py` and capture each PASS line. This checks the existing desk, including its chat route. The terminal commands exercise the new claims tool. Record the observed output in `guide-docs/build/test-report.md`.

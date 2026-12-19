# Module 3a requirements

Add one MCP tool, `get_my_expense_claims`, in `finnacle_mcp_server/server.py`. It returns an employee's expense claims from the synthetic course CSV as a JSON list. This module exercises the tool through the terminal client. Module 3b connects it to the chat agent.

| Requirement | How to verify it |
| --- | --- |
| **Zero inputs.** The tool exposes no arguments. Use a Pydantic input model that accepts no fields. | The locked test inspects the registered tool and verifies that its input schema has no properties. |
| **Desk-supplied identity.** Read `asker_id` from the desk's request metadata (`_meta`) using `asker_id_from(ctx)`. Use this ID alone to select an employee's claims. | Review the helper call and filter. Run the terminal checks as E017 and E012 to verify that each result belongs to its respective asker. |
| **Missing asker.** A call with no asker ID fails with an error that contains “asker.” A supplied ID with no matching claims returns an empty list. | The locked tests call the tool without metadata and with the unknown ID E999. |
| **Own claims, newest first.** Read `data/expense_claims.csv` on each valid call and return only the asker's rows, sorted by expense date from newest to oldest. E017 receives only EXP-0033. E012 receives EXP-0031 followed by EXP-0027. | The locked tests verify the employee and order. Confirm the same results with `uv run tools_check.py --as E017` and `uv run tools_check.py --as E012`. |
| **Consistent records.** Each record includes `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount`, `status`, `decided_by`, and `submitted_on`. Both dates use YYYY-MM-DD, amounts are whole rupees as JSON numbers, and an empty `decided_by` stays an empty string. Document these fields and formats in the tool description. | The locked tests check the core fields and expense date. Review a returned record against the CSV and inspect the tool description. |

Keep `mcp==1.30.0`, the given wiring and the locked tests. Server logs use standard error because standard output carries MCP messages. Completion requires the locked suite and all `uv run check.py` checks to pass.

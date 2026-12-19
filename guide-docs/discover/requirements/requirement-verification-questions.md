# Module 3a design questions

MCP, short for Model Context Protocol, is how the desk calls functions on a tool server. This exercise adds one function for looking up an employee's own expense claims. Fill in the `[Answer]:` lines and save this file.

## 1. Where does the tool get the employee ID?

- **A. Read the desk's `asker_id` from request metadata (`_meta`) and expose zero tool arguments. Recommended.** The desk supplies the identity, so the model has no employee field to fill in.
- B. Expose an employee ID argument on the tool.
- C. Read the employee ID out of the message text.
- D. Default to the employee from the previous request.
- Other (please describe).

[Answer]: A. Read the desk-supplied `asker_id` from `_meta` and expose zero model-facing tool arguments. Use the given helper to read metadata as an object.

## 2. How should a missing asker differ from an asker with no matching claims?

- **A. Report an error containing “asker” when metadata has no asker ID. Return an empty JSON list for a supplied ID with no matching claims. Recommended.** The caller can tell an incomplete request from a valid lookup with no rows.
- B. Return an empty list for both.
- C. Return the same error for both.
- D. Use a default employee when the asker is missing.
- Other (please describe).

[Answer]: A. Raise an error containing “asker” if the request does not supply an asker ID. Return an empty JSON list for a supplied ID with no matching claims.

## 3. Which date defines “newest first”?

- **A. Sort by the expense date, newest first. Recommended.** This puts the employee's most recent expense first even if it was filed out of order.
- B. Sort by the submission date, newest first.
- C. Sort by claim ID, highest first.
- D. Use the row order in the CSV.
- Other (please describe).

[Answer]: A. Sort by `expense_date` from newest to oldest.

## 4. What should each claim contain?

- **A. Return all nine CSV fields, with ISO dates (YYYY-MM-DD), whole rupees as JSON numbers, and an empty string for an empty `decided_by`. Recommended.** This gives callers a predictable record with the same fields for decided and pending claims.
- B. Return only the claim ID, date and status.
- C. Return all nine fields but format amounts as currency display strings.
- D. Omit `decided_by` on pending claims.
- Other (please describe).

[Answer]: A. Return all nine CSV fields. Keep dates in YYYY-MM-DD format, return amounts as whole rupees in JSON numbers, and preserve an empty `decided_by` as an empty string.

## 5. When should the tool read the claims file?

- **A. Read the CSV on each call. Recommended.** The workshop file is small, and each lookup can reflect the current file.
- B. Load one copy when the server starts.
- C. Keep a cached copy for several minutes.
- D. Load the CSV into memory when the first employee asks.
- Other (please describe).

[Answer]: A. Read the claims CSV on every valid call so the response reflects the current file.

## Assumptions

- The only application change is `get_my_expense_claims` and the supporting input model or imports in `finnacle_mcp_server/server.py`.
- The supplied FastMCP process, `asker_id_from(ctx)` helper and terminal client handle the connection and identity metadata. The claims lookup returns only matching rows from the synthetic course CSV.
- Module 3a verifies the claims tool through the MCP terminal client. Module 3b connects the tool to the chat agent.

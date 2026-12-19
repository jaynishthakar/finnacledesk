# Module 5 execution plan

## 1. Complete the decision functions

Change only `links.py`. Implement `sign()` and `make_token()` first, then `check_token()` so it authenticates the claim ID, decision, and expiry before deciding whether the link can be used. Finish with `record_decision()`, which updates a waiting claim in one SQL statement and returns whether the row changed. The supplied `approvals.py` handles the key and commits the transaction.

Keep the given files and locked `tests/test_module5.py` as supplied in starter commit `85ef531`. Use the existing tests. Compare the final application diff with the starter before running the checks.

## 2. Verify the terminal and web flows

1. Run `uv run pytest tests/test_module5.py` and `uv run pytest`. The locked tests exercise the token format, signature verification, expiry boundary, and repeated decisions.
2. Run `uv run approvals.py list` with an isolated claims database. Reuse an existing waiting workshop claim from a database copy when available. If no claim has been waiting, file the supplied RC-10 as E013 with `uv run ask.py --receipt receipts/RC-10.png --as E013` and `uv run ask.py "Yes, file it" --as E013`. If the claim was already decided during this module, use the captured results from that run. Confirm the Approve link twice using `uv run approvals.py decide "<approve link>"` and capture the first decision and the repeat response. Keep the signing key and active links out of the report.
3. In an isolated web check, exercise `POST /api/chat` and the manager flow. Verify that `/manager` lists both choices, opening the Approve link leaves the claim waiting, and submitting Confirm records the decision only once. Run `uv run check.py` and capture the actual output in `guide-docs/build/test-report.md`.

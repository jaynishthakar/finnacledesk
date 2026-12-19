# Module 5 code generation plan

## Implement the four functions

- [x] In `links.py`, implement `sign()` with Python's `hmac` and `hashlib.sha256`. Encode the payload as UTF-8 and return the lowercase hexadecimal digest. Use the supplied key argument and keep it out of output.
- [x] In `make_token()`, join the claim ID, `approve` or `reject`, and the integer expiry with dots. Sign that text and append the signature as the fourth field.
- [x] In `check_token()`, require exactly four fields and validate the claim ID, decision, expiry digits, and 64-character signature. Recompute the signature over the original first three fields and compare it with `hmac.compare_digest`. Return `("invalid", "", "")` for a malformed token or a signature mismatch. Only after the signature matches, compare the supplied UTC time with the expiry. Return `("expired", claim_id, decision)` when `now >= expires_at`, otherwise return `("ok", claim_id, decision)`.
- [x] In `record_decision()`, run one parameterized `UPDATE` with `WHERE claim_id = ? AND status = 'manager_review'`. Set `status` to the supplied value and `decided_by` to `manager`. Return whether the row count is one. Skip any status read before the update. Leave the transaction and commit to `approvals.py`.

## Verify the result

- [x] Compare the application diff with starter commit `85ef531` to confirm that only `links.py` changed and the locked tests still match the starter. Run `uv run pytest tests/test_module5.py` and `uv run pytest` and capture both summaries.
- [x] Use isolated claims data for the terminal checks. Run `uv run approvals.py list` and verify the waiting claim has Approve and Reject links. Use an existing waiting workshop claim if available. If no claim has been waiting, file RC-10 as E013 using the course's receipt and confirmation commands. If the claim was already decided in this module, use the earlier captured output. Run `uv run approvals.py decide "<approve link>"` twice and record the messages `Decision recorded: approved` and `Decision already recorded`. Keep the signing key and token values out of the report.
- [x] Exercise `POST /api/chat` and the manager routes with isolated claims data. Check that `GET /manager` shows both links and `GET /approve` leaves the claim waiting. Submit `POST /approve` to confirm, then verify that another confirmation preserves the recorded decision. Run `uv run check.py` and quote the observed results in `guide-docs/build/test-report.md`.

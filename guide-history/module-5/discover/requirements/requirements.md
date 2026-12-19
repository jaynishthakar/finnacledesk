# Module 5 requirements

Complete `sign()`, `make_token()`, `check_token()`, and `record_decision()` in `links.py`. The starter supplies the manager's inbox and confirmation page. Opening a link shows the decision for review. Confirming it can update the claim.

| Requirement | How to verify it |
| --- | --- |
| **Build a signed link token.** Use `claim_id.decision.expiry.signature`. Compute the HMAC-SHA256 signature over the first three fields joined by dots, encoded as UTF-8 and signed with the supplied secret key. Return a 64-character lowercase hexadecimal signature. | Run the locked tests for the known signature and the `approve` token. |
| **Reject invalid and expired tokens.** Require four fields with an `EXP-` claim ID followed by digits, an `approve` or `reject` decision, a numeric UTC expiry in whole seconds, and a 64-character hexadecimal signature. Use `hmac.compare_digest` to check the signature. A changed, malformed, empty, or wrong-key token returns `("invalid", "", "")`. After verification, a token at or after expiry returns `("expired", claim_id, decision)`. A valid, unexpired token returns `("ok", claim_id, decision)`. | Run the locked tests for changed fields, wrong keys, malformed input, expiry, and the exact expiry boundary. Review that validation precedes expiry. |
| **Record only the first confirmed decision.** Use one parameterized SQL update that matches the claim ID and `status = 'manager_review'`. Set the new status and `decided_by = 'manager'`. Return whether one row changed. A second confirmation leaves the claim unchanged. `approvals.py` owns the transaction and commit. | Run the locked tests for the first and repeated decisions and a claim in another status. Verify the waiting claim and its two links in the terminal, then confirm twice. |

`approvals.py` owns the signing key in the ignored `data/approval.key` file. The four functions use the key argument without reading or logging the key. Keep the supplied files and locked tests intact. Completion also requires the full suite, the chat and approval route checks, and `uv run check.py`.

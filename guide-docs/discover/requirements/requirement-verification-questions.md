# Module 5 design questions

## Assumptions

- Module 4 already decides when a claim needs human review. The Module 5 starter supplies the inbox, confirmation page, and approval workflow. Our application changes will be limited to `links.py`.
- `approvals.py` supplies the secret key and the current UTC time to `links.py`. Receipt age still uses the separate classroom business date. The signing key stays in `data/approval.key`, which Git ignores.
- We will use the locked tests and the course's terminal and route checks. The starter creates the local claims database when needed. I found no existing `data/claims.db` at setup, so we will check for a waiting claim when we reach the course's live verification.

## 1. When does a validly signed link expire, and what should the check return?

- A. **Recommended.** At or after the expiry, return `expired` with the claim ID and decision. This matches the starter contract and includes the exact boundary.
- B. Treat the link as valid for the exact expiry second.
- C. Return `expired` with empty claim and decision fields.
- D. Other (please describe).

[Answer]: A. At or after expiry, return `expired` with the claim ID and decision.

## 2. How should verification handle signatures and expiry?

- A. **Recommended.** Check the token format and signature before deciding whether it has expired. Compute HMAC-SHA256 over the claim ID, decision, and expiry joined by dots, then compare with `hmac.compare_digest`. This checks that the desk issued all three fields before trusting the expiry.
- B. Check expiry before checking the signature.
- C. Sign only the claim ID and decision.
- D. Other (please describe).

[Answer]: A. Check format and signature before expiry. Use HMAC-SHA256 over the first three dot-separated fields and compare with `hmac.compare_digest`.

## 3. Which tokens should count as malformed?

- A. **Recommended.** Require `EXP-` followed by digits, `approve` or `reject`, an expiry written in digits, and a 64-character hexadecimal signature in four dot-separated fields. Return `("invalid", "", "")` for malformed inputs, including the empty string. This follows the starter format and gives callers one clear invalid result.
- B. Accept any claim ID as long as the signature matches.
- C. Accept any decision word and let the caller interpret it.
- D. Other (please describe).

[Answer]: A. Require the four fields in the starter format. Return `("invalid", "", "")` for malformed input, including an empty token.

## 4. How should confirmation handle a second click?

- A. **Recommended.** Use one SQL update guarded by the claim ID and `status = 'manager_review'`. Return whether a row was updated, and let `approvals.py` commit. The database checks the waiting status at the moment it writes, so a second confirmation cannot replace the first.
- B. Read the status first, then update the claim in a separate statement.
- C. Let the most recent confirmation replace the previous decision.
- D. Other (please describe).

[Answer]: A. Use one update guarded by the claim ID and waiting status. Use the row count to determine the result and leave the commit to `approvals.py`.

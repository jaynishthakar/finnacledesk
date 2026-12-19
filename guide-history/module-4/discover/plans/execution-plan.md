# Module 4 execution plan

## 1. Implement the claim decision

Limit application edits to `decide_claim()` in `claim_rules.py`. Use the supplied claim, rules, earlier claims, and course date. Compute the grade limit, deadline, and duplicate checks in rule order, using date values and one set of normalized vendor and date pairs. Return all three explanations and choose the outcome using the approved precedence for duplicate refusal, late refusal, approval, and manager review.

Use the supplied receipt reader, confirmation flow, decision wrapper, claim storage, and locked `tests/test_module4.py` as given. The wrapper supplies the rule inputs and applies the desk's additional automatic-approval checks. The decision function uses only its arguments.

## 2. Verify the rules and receipt workflow

1. Review the diff against starter commit `e5e9bc9` for the agreed edit scope. Run `uv run pytest tests/test_module4.py` and capture the summary. The starter reported `11 failed in 0.27s`. The locked tests cover decision precedence, thresholds, vendor normalization, and explanations.
2. Run `uv run pytest` to verify the earlier modules still pass.
3. Run `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`. Confirm that the receipt waits for confirmation and then reports “Approved automatically (AUTO-001).” Use the same test claims database for the two commands. Keep RC-01 available for the student's done checks.
4. Verify receipt confirmation through `POST /api/chat` using a fresh test database so the CLI filing does not turn the route check into a duplicate. Run `uv run check.py` and capture every PASS line. Record observed results in `guide-docs/build/test-report.md`.

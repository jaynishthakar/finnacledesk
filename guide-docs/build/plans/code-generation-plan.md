# Module 4 code generation plan

## Implement the decision

- [x] In `claim_rules.py`, complete `decide_claim()` using the supplied claim, rule card values, earlier claims, and course date. Preserve its signature and return format.
- [x] For FIN-001, look up the limit for the claim's grade and compare the numeric amount with it. The exact limit passes. An unknown grade limit or an amount above the limit fails the check. Describe the grade and the amount compared, formatting whole rupees with grouping commas.
- [x] For FIN-003, parse the expense date as a `datetime.date` and subtract it from the supplied course date. Compare the resulting age in days with `rules["max_age_days"]`. Day 30 passes with the course rule card. Day 31 fails. Show the age and the limit in the explanation.
- [x] For FIN-008, normalize vendor names by collapsing extra whitespace and comparing case-insensitively. Convert expense dates to `datetime.date` values. Build one set of normalized vendor and date pairs from `earlier_claims`, then use one lookup for the confirmed claim. Describe whether that vendor and date already appear together.
- [x] Build all three check records in order FIN-001, FIN-003, FIN-008, each with `rule_id`, `name`, a plain-language `checked` comparison, and a Boolean `passed`. Choose the outcome after recording the checks. Return `refused` under FIN-008 for a duplicate, then `refused` under FIN-003 for a late claim. Return `approved` under AUTO-001 when all three pass. Use `manager_review` with an empty `decided_by` for the remaining cases.

## Verify the result

- [x] Review the diff against starter commit `e5e9bc9` for the single application file. Confirm the function uses only its arguments and the locked tests match the starter. Run `uv run pytest tests/test_module4.py` and `uv run pytest`, then record both summaries.
- [x] Run `uv run ask.py --receipt receipts/RC-14.png --as E012` and `uv run ask.py "Yes, file it" --as E012` against the same test claims database. Check that the receipt waits for confirmation before showing “Approved automatically (AUTO-001).” Reserve RC-01 for the student's done checks.
- [x] Verify receipt confirmation through `POST /api/chat` with a fresh test database. Run `uv run check.py` and record actual results in `guide-docs/build/test-report.md`.

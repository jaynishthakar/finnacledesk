# Module 4 requirements

Complete `decide_claim()` in `claim_rules.py` so a confirmed receipt gets a course-rule decision and an explanation. The starter handles receipt reading, confirmation, storage, and the desk's additional automatic-approval checks.

| Requirement | How to verify it |
| --- | --- |
| **Check the grade limit, deadline, and duplicate status.** Record FIN-001, FIN-003, and FIN-008 in that order. FIN-001 passes at or below a known grade limit. FIN-003 uses the difference between the supplied course date and the expense date. At 30 days the check passes. At 31 days it fails. FIN-008 matches normalized vendor names and expense dates against a set built once from the employee's earlier claims. | The locked tests cover grade limits, the 30- and 31-day boundary, vendor normalization, and the same vendor on a different date. |
| **Choose the outcome.** Refuse a duplicate under FIN-008, even if it is also late. Refuse a late, nonduplicate claim under FIN-003. Approve under AUTO-001 only when all three checks pass. | The locked tests cover approval, duplicate refusal, late refusal, and a claim that is both late and duplicate. |
| **Escalate uncertain or over-limit claims.** When the meal limit is unknown or exceeded and both refusal checks allow the claim through, return `manager_review` with an empty `decided_by`. | The locked tests cover a missing grade limit and an amount one rupee above the grade limit. |
| **Keep the decision pure and explain it.** Use only the supplied claim, rules, earlier claims, and date. The caller handles AI, files, the database, and the clock. Return `decision`, `decided_by`, and all three checks. Each check includes `rule_id`, `name`, a plain-language `checked` comparison, and a Boolean `passed`. Show whole-rupee amounts with grouping commas. | Review the function for external calls and check the test assertions on check order and comparison text. |

Completion requires the targeted and full test suites, the course's RC-14 receipt check as E012, and `uv run check.py` to pass.

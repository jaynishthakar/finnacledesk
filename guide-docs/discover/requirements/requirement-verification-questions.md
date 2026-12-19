# Module 4 design questions

Gemini extracts facts from the receipt. The employee reviews those facts and confirms the claim. The exercise fills in the Python function that evaluates the confirmed claim. Fill in each `[Answer]:` line and save this file.

## 1. How should the meal-limit check handle the boundary?

- **A. Use the employee's grade limit. The exact limit passes. An over-limit amount or a missing grade limit goes to manager review when there is no reason to refuse the claim. Recommended.** The desk can approve only when it has enough information to verify the amount.
- B. Treat a claim at the exact limit as over the limit.
- C. Give all grades the same cap.
- D. Treat a missing grade limit as an automatic pass.
- Other (please describe).

[Answer]: A. Compare the amount with the employee's grade limit. An amount exactly at the limit passes. An over-limit amount or a missing grade limit goes to manager review if neither refusal rule applies.

## 2. How should the deadline be calculated?

- **A. Subtract the expense date from the supplied course date as date values and compare the age to the rule card's limit. At 30 days the deadline check passes. At 31 days it fails under FIN-003. Recommended.** Date arithmetic gives the same result wherever the course runs.
- B. Use the computer's current date.
- C. Base the age on the submission date.
- D. Treat a claim exactly 30 days old as late.
- Other (please describe).

[Answer]: A. Subtract the expense date from the supplied course date using date values. Compare the resulting age to the rule card's deadline. Exactly 30 days passes. At 31 days the deadline check fails under FIN-003.

## 3. What makes two claims duplicates?

- **A. Compare vendor names after normalizing case and extra spaces. Use a set of normalized vendor and date pairs from earlier claims. Recommended.** This identifies the same vendor on the same day without matching a separate expense on another day.
- B. Match only the exact spelling and spacing of the vendor.
- C. Match the vendor alone, regardless of date.
- D. Compare the date alone.
- Other (please describe).

[Answer]: A. Normalize vendor names by ignoring case and extra whitespace, then use the normalized vendor and the expense date as a pair. Build the set of earlier pairs once and check whether it contains the confirmed claim's pair.

## 4. Which decision should the function return?

- **A. Record all three checks in the order FIN-001, FIN-003, FIN-008. Refuse duplicates under FIN-008, then late claims under FIN-003. Approve under AUTO-001 only when all three checks pass. Otherwise return `manager_review` with an empty `decided_by`. Recommended.** This keeps the full explanation and gives a duplicate priority when a claim is also late.
- B. Run the checks in the same order and stop at the first failure.
- C. Refuse late claims before checking whether they are duplicates.
- D. Return manager review for every failed check, including a duplicate.
- Other (please describe).

[Answer]: A. Always record FIN-001, FIN-003, and FIN-008 in that order. Refuse a duplicate under FIN-008 even if it is also late. Refuse a late, nonduplicate claim under FIN-003. If all three checks pass, return `approved` with `AUTO-001`. Otherwise return `manager_review` with an empty `decided_by`.

## 5. What should appear in each check's explanation?

- **A. Return the rule ID, name, what was compared, and whether it passed. Describe the comparison in plain language and format whole rupees with grouping commas. Recommended.** An employee can see which input and rule produced each check.
- B. Return only the pass or fail result.
- C. Return rule IDs with the final decision.
- D. Explain only the rule that determines the outcome.
- Other (please describe).

[Answer]: A. Include `rule_id`, `name`, a plain-language `checked` comparison, and a Boolean `passed`. Format whole-rupee amounts with grouping commas, such as ₹1,200.

## Assumptions

- The exercise fills `decide_claim()` in `claim_rules.py`. The function gets the confirmed claim, rule values, that employee's earlier claims and the course date as arguments.
- The starter handles receipt reading, confirmation, claim storage and its additional automatic-approval checks. The rule function operates on the supplied values alone.
- Module 4 starts with the receipt decision function still empty. The live receipt submission comes after implementation and the offline tests.

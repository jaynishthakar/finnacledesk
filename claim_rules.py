"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    def rupees(amount: float) -> str:
        return f"₹{amount:,.0f}" if float(amount).is_integer() else f"₹{amount:,.2f}"

    grade = claim["grade"]
    amount = claim["amount"]
    limit = rules["meal_limit"].get(grade)
    meal_passed = limit is not None and amount <= limit
    if limit is None:
        meal_detail = f"{rupees(amount)} claimed with no known meal limit for grade {grade or 'unknown'}"
    else:
        meal_detail = f"{rupees(amount)} compared with the grade {grade} limit of {rupees(limit)}"

    expense_date = date.fromisoformat(claim["expense_date"])
    age_days = (today - expense_date).days
    max_age_days = rules["max_age_days"]
    deadline_passed = age_days <= max_age_days

    vendor = " ".join(claim["vendor"].split())
    earlier_pairs = {
        (" ".join(earlier["vendor"].split()).casefold(), date.fromisoformat(earlier["expense_date"]))
        for earlier in earlier_claims
    }
    duplicate = (vendor.casefold(), expense_date) in earlier_pairs
    duplicate_detail = (
        f"An earlier claim matches {vendor} on {expense_date}" if duplicate
        else f"No earlier claim matches {vendor} on {expense_date}"
    )

    checks = [
        {"rule_id": "FIN-001", "name": "Meal limit", "checked": meal_detail, "passed": meal_passed},
        {"rule_id": "FIN-003", "name": "Submission deadline",
         "checked": f"Days since the expense ({age_days}) compared with the {max_age_days}-day deadline",
         "passed": deadline_passed},
        {"rule_id": "FIN-008", "name": "Duplicate claim", "checked": duplicate_detail, "passed": not duplicate},
    ]

    if duplicate:
        decision, decided_by = "refused", "FIN-008"
    elif not deadline_passed:
        decision, decided_by = "refused", "FIN-003"
    elif meal_passed:
        decision, decided_by = "approved", "AUTO-001"
    else:
        decision, decided_by = "manager_review", ""

    return {"decision": decision, "decided_by": decided_by, "checks": checks}

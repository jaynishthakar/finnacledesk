"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re


STAFF_ID = re.compile(r"\b[Ee][0-9]{3,4}\b")


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    own_id = asker_id.upper()
    if any(staff_id.upper() != own_id for staff_id in STAFF_ID.findall(text)):
        return {
            "title": "Only your own claims",
            "reason": "You can only see your own expense claims. Other employees' claims are private.",
        }
    return None

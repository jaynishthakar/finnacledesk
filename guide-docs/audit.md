## Start and Discover questions, 2026-12-19T10:19:32Z

**Student said**

```
Start Module 5 in my FinnacleDesk folder. Use the Module 5 starter, follow the same G.U.I.D.E. workflow, and explain what we’re building. Don’t change the student pack.
```

**Course prompt** (Module 5, section 2 of the student guide)

```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how a person stays in charge of an AI system's decisions, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4, claims that can't be approved automatically are marked for the manager's review. In this module the manager decides them, by opening an Approve or a Reject link and pressing Confirm.

Two things must be true, and both are enforced in code. A link can't be forged or altered: each one carries an HMAC-SHA256 signature made with a secret key that only the desk holds, so changing a single character breaks it. And only the first decision counts: if the manager clicks Approve twice, or Approve and then Reject, the second click changes nothing, even if both arrive at the same moment.

Those two pieces are mine: four functions in `links.py`.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `links.py`: the four empty functions, `sign()`, `make_token()`, `check_token()` and `record_decision()`. Their docstrings are the contract, including the token's exact form.
- `approvals.py`: holds the secret key in `data/approval.key`, stores each link's expiry, and calls your functions. Its commands `uv run approvals.py list` and `uv run approvals.py decide "<link>"` test the links from the terminal.
- `approval_pages.py`: the manager's pages, `/manager` and `/approve`.
- `tests/test_module5.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill in the four functions in `links.py`.
</task>

<rules>
- Use Python's `hmac` and `hashlib` modules for the signature, and compare signatures with `hmac.compare_digest`, never `==`, so the time taken doesn't reveal how much of a forged signature was right.
- "First click wins" is one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`; its row count says whether this click was first. Don't read the status first and then write: two clicks at the same moment could both pass the read.
- `record_decision()` doesn't commit; `approvals.py` runs it inside its own transaction.
- Never print, log or commit the key. `data/approval.key` is already in `.gitignore`.
- Change only `links.py`.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module5.py` passes.
2. `uv run pytest` passes every test, including the earlier modules'.
3. `uv run approvals.py list` shows a waiting claim with an Approve and a Reject link (Sneha's RC-10, filed in Module 4's done checks). If the list is empty because you already decided that claim earlier in this module, don't file anything: quote the output you printed then. Only if no claim has been waiting at any point, file it first: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`.
4. `uv run approvals.py decide "<the Approve link>"` prints "Decision recorded: approved", and running it again prints "Decision already recorded".
5. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the four functions in `links.py`; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done** — Archived the Module 4 notes, copied and checked all 64 supplied starter files, and saved the starting point as commit `85ef531`. Read how the receipt flow reaches the manager's inbox and how the supplied pages call `links.py`. Wrote the Module 5 questions and assumptions.

**Decision** — Keep the student pack as supplied and review the student's answers before drafting requirements for the four functions.

**Starter evidence** — `uv sync --locked --offline` checked the installed packages. The locked Module 5 tests printed `9 failed in 0.09s` because the four functions are unfinished. The given approval tests printed `7 passed in 3.43s`. The archived Module 4 notes match the notes from `29df7ed`.

## Discover requirements, 2026-12-19T10:23:18Z

**Student said**

```
Use the recommended answers and draft the Module 5 requirements.
```

**Done** — Recorded all four recommended answers and drafted the requirements for token creation, verification, expiry, and recording the manager's decision.

**Decision** — Verify the token before evaluating its expiry, treat the exact expiry second as expired, and update only a waiting claim. The requirements await student approval.

## Discover execution plan, 2026-12-19T10:24:25Z

**Student said**

```
I approve the Module 5 requirements. Go ahead and draft the execution plan.
```

**Done** — Drafted the order of work in `links.py` and the checks through the existing test suite, terminal commands, and web routes.

**Decision** — The student approved the requirements. Use isolated claims data for verification and keep the given code and locked tests as supplied. The execution plan awaits student approval.

## Build code generation plan, 2026-12-19T10:25:25Z

**Student said**

```
I approve the Module 5 execution plan. Go ahead and draft the code generation plan.
```

**Done** — Drafted the code and verification checklist for signing, checking expiry, recording the first confirmation, and verifying the terminal and browser routes.

**Decision** — The student approved the execution plan. The code generation plan awaits approval before any edits to `links.py`.

## Build implementation approval, 2026-12-19T10:28:42Z

**Student said**

```
I approve the Module 5 code generation plan. Go ahead and implement the four functions in links.py in FinnacleDesk and run the Module 5 checks. Don’t change the student pack.
```

**Done** — Implemented the four functions in `links.py` for signing, token creation and validation, and recording a decision on a waiting claim.

**Decision** — Verify the approved behavior with the locked tests and isolated terminal and web checks. Keep the student pack as supplied.

**Build evidence** — The Module 5 tests reported `9 passed in 0.10s`, and the full suite reported `59 passed in 68.63s (0:01:08)`. In an isolated database, the waiting RC-10 claim for E013 had both links. Its first Approve confirmation printed `Decision recorded: approved` and the second printed `Decision already recorded: approved. Nothing was changed.` The manager routes preserved the approval on repeat Approve and later Reject, and employee chat reported that the manager approved the claim. Setup reported `Results: 9/9 checks passed`. The [test report](build/test-report.md) records the outputs with approval link values redacted.

## Deploy local commit and transition, 2026-12-19T10:34:33Z

**Student said**

```
make a commit but dont push to remote. then proceed with 6
```

**Done** — Recorded the student's instruction to commit locally and continue. The build test report contains the verification completed for Module 5.

**Decision** — Save Module 5 using the course's commit message, keep the transition local, and archive these notes when installing the Module 6 starter.

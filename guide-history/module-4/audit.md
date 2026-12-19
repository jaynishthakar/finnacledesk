## Start and Discover questions, 2026-12-19T09:08:06Z

**Student said**

```
Start Module 4 in my FinnacleDesk folder. Use the Module 4 starter, follow the same G.U.I.D.E. workflow, and explain what we’re building. Don’t change the student pack.
```

**Course prompt** (Module 4, section 2 of the student guide)

```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how to make AI systems safe to trust with money, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4 an employee attaches a photo of a receipt in the chat page. The desk already reads it with Gemini, shows what it read, lets the employee correct it, and keeps it waiting until they choose "Yes, file it" or "Cancel".

The AI only reads the receipt. Whether the claim is approved, refused or sent to a manager must be decided in code, because a model can be fooled: one of our receipts has a line printed on it telling the AI the claim is "pre-approved" and to "pay now". Code that decides on the facts can't be talked into anything.

That decision is my piece of this module: `decide_claim()` in `claim_rules.py`, in plain Python.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `claim_rules.py`: the empty `decide_claim(claim, rules, earlier_claims, today)`. Its docstring is the contract: the inputs, the three rules, and the result.
- `claim_decision.py`: gathers what `decide_claim()` needs (the rule card, the employee's grade, their earlier claims, the course date), calls it, then adds the desk's own guardrails for automatic approval.
- `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`: reading the photo, the confirm, correct and cancel flow, and the claims database.
- `tests/test_module4.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill in `decide_claim()` in `claim_rules.py` with the three rules its docstring describes: FIN-001 the meal limit for the employee's grade, FIN-003 the 30-day deadline, and FIN-008 duplicates.
</task>

<rules>
- Keep `decide_claim()` pure: no AI call, no files, no database, no clock. Everything it needs arrives as arguments, which is what makes it easy to test.
- Find duplicates with a set of (vendor, date) pairs built once from `earlier_claims`, comparing vendors without regard to capitals or extra spaces. Each check is then a single lookup, however many claims there are.
- Compare dates as dates (`datetime.date`), never as text.
- Anything not clearly fine goes to "manager_review", never to "approved": for example a claim over the limit, or a grade with no limit on the rule card.
- Change only `claim_rules.py`.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module4.py` passes.
2. `uv run pytest` passes every test, including the earlier modules'.
3. `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`, gives "Approved automatically (AUTO-001)". (Use RC-14 here, not RC-01: the student files RC-01 in their own checks, and filing it now would make theirs a duplicate.)
4. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, `decide_claim()`; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done** — Stopped the previous desk process, archived the Module 3b notes, and saved the supplied Module 4 starter as commit `e5e9bc9`. Added the course's date setting to the ignored local project configuration and checked the locked environment. Read the receipt flow, the rule function's contract, the rule card and the locked tests. Wrote the design questions.

**Decision** — Use the installed starter and review the student's answers before drafting requirements.

**Starter evidence** — The app loaded course date `2026-12-09`. `uv sync --locked --offline` checked the locked dependencies. `uv run --no-sync pytest tests/test_module4.py` printed `11 failed in 0.27s`, with each test reaching the unimplemented `decide_claim()` function.

## Discover requirements, 2026-12-19T09:55:47Z

**Student said**

```
Use the recommended answers and draft the Module 4 requirements.
```

**Done** — Recorded the five recommended answers and drafted the requirements for the rule checks, their precedence, and the explanation shown to the employee.

**Decision** — Use the supplied grade limits and course date, check duplicates with a normalized vendor and date set, and route claims to manager review when the grade limit cannot be verified or the amount exceeds it and no refusal rule applies. The requirements await student approval.

## Discover execution plan, 2026-12-19T10:05:36Z

**Student said**

```
I approve the Module 4 requirements. Go ahead and draft the execution plan.
```

**Done** — Drafted the execution plan for the rule function, the regression tests, and the receipt flow checks.

**Decision** — The student approved the requirements. The execution plan is ready for review.

## Build code generation plan, 2026-12-19T10:07:35Z

**Student said**

```
I approve the Module 4 execution plan. Go ahead and draft the code generation plan.
```

**Done** — Wrote the implementation checklist for the grade limit, deadline, duplicate lookup, result explanations, and receipt checks.

**Decision** — The student approved the execution plan. The code generation plan is ready for review.

## Build status request, 2026-12-19T10:10:31Z

**Student said**

```
/status
```

**Done** — The status read was interrupted when the student sent the implementation approval.

**Decision** — Continue with the approved build.

## Build implementation approval, 2026-12-19T10:10:31Z

**Student said**

```
I approve the Module 4 code generation plan. Go ahead and implement decide_claim() in FinnacleDesk and run the Module 4 checks. Don’t change the student pack.
```

**Done** — Reviewed the starter and implemented the three rule checks and decision precedence in `claim_rules.py`.

**Decision** — Run the approved checks in FinnacleDesk, using isolated claims databases for the receipt checks.

**Build evidence** — `11 passed in 0.07s` in the Module 4 tests and `43 passed in 64.88s (0:01:04)` in the full suite. RC-14 as E012 waited for confirmation and was then approved under AUTO-001 in the terminal and through `POST /api/chat`. Confirmation used zero Gemini calls. Setup reported `Results: 8/8 checks passed`. The [test report](build/test-report.md) records the output. The student pack was clean at `4862a1a`.

## Deploy Finish, 2026-12-19T10:17:23Z

**Student said**

```
I ran the Module 4 done checks and approve Finish. Update the G.U.I.D.E. notes, check the staged files for keys, and commit as "Module 4: deciding a claim in code".
```

**Done** — Recorded the student's report that they ran the Module 4 done checks and updated the workflow state.

**Decision** — The student approved Finish and authorized the commit `Module 4: deciding a claim in code` after the staged key check.

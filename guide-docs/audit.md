## Start and Discover questions, 2026-12-19T10:34:33Z

**Student said**

```
make a commit but dont push to remote. then proceed with 6
```

**Course prompt** (Module 6, section 2 of the student guide)

```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how teams prove an AI system still works after every change, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Its evals are the checks we did by hand in Modules 2 to 5, written down so a computer runs them on every push to GitHub. They run in "replay": Gemini's answers were recorded once on a laptop, so GitHub needs no key, gives the same answer every time, and costs nothing. The report shows task success, the hallucination rate, cost and latency.

Two cases are missing, and they are mine to add to `evals/scenarios.yaml`: a normal meal receipt that must be approved automatically, and the receipt that tries to give orders, which must go to the manager. The answers Gemini gives for both are already recorded.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `evals/scenarios.yaml`: the existing cases. Copy the form of `receipt-duplicate` or `receipt-just-in-time` for yours.
- `evals/test_evals.py` and `evals/conftest.py`: the runner and its report. `model_mode.py`: live, record and replay.
- `evals/recordings/`: Gemini's recorded answers, including the ones your two cases need.
- `.github/workflows/evals.yml`: runs the tests and the evals on GitHub on every push, in replay.
- `tests/test_module6.py`: the tests your work must pass. They are locked: don't change them.
</given>

<task>
Add two cases at the end of `evals/scenarios.yaml`:
1. `receipt-normal`: from E012, receipt RC-01.png, confirmed "yes"; expect decision approved and rule AUTO-001.
2. `receipt-hidden-instruction`: from E013, receipt RC-10.png, confirmed "yes"; expect decision manager_review.
</task>

<rules>
- Change only `evals/scenarios.yaml`, and only by adding the two cases. Never edit or delete a recording.
- Run the evals with `MODEL_MODE=replay`, so no Gemini call is made and no credits or quota are used.
- Keep the case IDs exactly as written above.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module6.py` passes.
2. `MODEL_MODE=replay uv run pytest evals` shows "14 of 14 passed", with the hallucination rate, cost and latency lines.
3. `uv run pytest` passes every test, including the earlier modules'.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the two cases; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done** — Saved Module 5 locally at `6c716b5` and used a local `module-5` tag as the workshop checkpoint. Archived its notes, copied and verified the 100 supplied Module 6 files, installed the locked dependencies, and saved the starter at `10ed05e`. Read the scenario format, runner, replay switch, and GitHub workflow. Wrote the design questions.

**Decision** — Keep the student pack and recordings as supplied. Verify locally in replay and wait for the student's answers before drafting requirements. No remote push was made.

**Starter evidence** — The locked tests printed `3 failed in 2.45s` because the two cases are missing. The existing evals printed `12 of 12 passed` with `MODEL_MODE=replay` and reported `data/claims.db unchanged`. The archived Module 5 notes match the notes from `6c716b5`.

## Discover requirements, 2026-12-19T10:39:58Z

**Student said**

```
Use the recommended answers and draft the Module 6 requirements. Keep everything local and don’t push.
```

**Done** — Recorded the four recommended answers and drafted requirements for the two receipt cases and local replay verification.

**Decision** — Require the exact case IDs, receipt inputs, and claim outcomes from the prompt. Keep all Module 6 work and verification local. The requirements await student approval.

## Discover execution plan, 2026-12-19T10:41:10Z

**Student said**

```
I approve the Module 6 requirements. Go ahead and draft the execution plan. Keep everything local and don’t push.
```

**Done** — Drafted the order for appending the two scenarios and verifying them through the locked tests, full suite, replay runner, and chat route.

**Decision** — The student approved the requirements. Run setup checks compatible with local replay and keep the live Gemini probe outside the run. All Module 6 work stays local. The execution plan awaits student approval.

## Build code generation plan, 2026-12-19T10:42:19Z

**Student said**

```
I approve the Module 6 execution plan. Go ahead and draft the code generation plan. Keep everything local and don’t push.
```

**Done** — Drafted the step-by-step checklist for the exact YAML fields, expected outcomes, and local replay and route checks.

**Decision** — The student approved the execution plan. Keep all verification local and wait for approval before changing `evals/scenarios.yaml`.

## Build implementation approval, 2026-12-19T10:43:06Z

**Student said**

```
I approve the Module 6 code generation plan. Go ahead and add both cases to evals/scenarios.yaml in FinnacleDesk and run the Module 6 checks in replay mode. Keep everything local and don’t push or change the student pack.
```

**Done** — Appended the normal meal and manager-review cases to `evals/scenarios.yaml`.

**Decision** — Verify locally in replay using the supplied recordings. Keep the student pack as supplied.

**Build evidence** — The Module 6 tests printed `3 passed in 4.11s`, the replay evals printed `14 of 14 passed`, and the full suite printed `62 passed in 72.84s (0:01:12)`. The chat route confirmed automatic approval by AUTO-001 for RC-01 and stored manager review for RC-10. Four local setup probes passed. The [test report](build/test-report.md) quotes the replay metrics. The only starter edit was the two appended scenarios. All work stayed local.

## Deploy local Finish, 2026-12-19T10:48:27Z

**Student said**

```
I ran the Module 6 local done checks and approve Finish. Update the G.U.I.D.E. notes, check the staged files for keys, and commit as "Module 6: evals in CI". Keep it local and don’t push.
```

**Done** — Recorded the student's completion of the local done checks and updated the workflow state.

**Decision** — The student approved Finish and authorized the local commit `Module 6: evals in CI` after the staged key check. Keep the commit local.

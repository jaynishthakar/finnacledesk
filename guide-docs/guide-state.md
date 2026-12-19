# G.U.I.D.E. state

- Module 6 — Evals in CI
- Stage — Finish approved. The student reported completing the Module 6 local done checks.
- Starter — `10ed05e` is the local commit for the supplied Module 6 starter. Module 5 is saved at `6c716b5` under the local `module-5` tag, with its notes archived in `guide-history/module-5`.
- Baseline — `3 failed in 2.45s` in `tests/test_module6.py`. The assertions found that the RC-01 and RC-10 cases are missing. The existing suite reported `12 of 12 passed` in replay.
- Goal — Add two replay cases that check automatic approval for a normal meal receipt and manager review for a receipt that tries to give instructions.
- Scope — Keep Module 6 work, verification, and Git activity local, as requested.
- Completed — Recorded the student's approval of the [requirements](discover/requirements/requirements.md), [execution plan](discover/plans/execution-plan.md), and [code generation plan](build/plans/code-generation-plan.md). Appended the two cases to `evals/scenarios.yaml` and recorded the replay and local route evidence in the [test report](build/test-report.md).
- Verification — `3 passed in 4.11s`, `14 of 14 passed` in replay, `62 passed in 72.84s (0:01:12)` in the full suite, and `Local setup checks: 4/4 passed`. The local chat route stored the two expected claim statuses.
- Finish record — The student authorized the local commit `Module 6: evals in CI`. See the [audit](audit.md).

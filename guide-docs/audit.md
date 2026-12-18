## Start and Discover questions, 2026-12-18T09:02:55Z

**Student said**

```
Start Module 2 in my FinnacleDesk folder. Use the Module 2 starter, follow the same G.U.I.D.E. workflow, and explain what we’re building. Don’t change the student pack.
```

**Course prompt** (Module 2, section 2 of the student guide)

```
<role>
Act as a careful Python engineer pairing with me. I am a student learning how retrieval-augmented generation (RAG) works, so explain your choices in plain words as you go.
</role>

<context>
FinnacleDesk is a Finance help desk that runs on my laptop. Module 1 works: every message reaches `handle(message, asker)` in `handler.py`, which asks Gemini and shows the reply with its token counts.

In this module the desk answers Finance questions from the company's handbook instead of from Gemini's memory. A finance team must be able to check every answer, so the desk finds the handbook rules closest to the question, gives them to Gemini, and shows as sources only the rules that the search really found. A rule ID that Gemini makes up, such as FIN-099, must never appear as a source.
</context>

<given>
These files are given and already work. Read them before you plan, and use them as they are:
- `build_index.py`: downloads the handbook (falling back to the saved copy in `handbook/`), cleans it, embeds each rule with Gemini (one `types.Content` per text) and stores it in Chroma. Only `split_into_rules()` is yours; it uses the given `RULE_ID_PATTERN`.
- `handbook_search.py`: `open_collection()` opens the index, and `embed_question()` turns a question into a vector. `search()` and `found_rule_ids()` are yours.
- `handler.py`: searches the handbook, gives the passages to Gemini, and uses `found_rule_ids()` to decide which rules to show as sources.
- `tests/test_module2.py`: the tests your work must pass. They use the saved handbook, a fake embedder and a throwaway index, so they need no key. They are locked: don't change them. If you want an extra test, add it in a new file.
</given>

<task>
Fill three functions, as their docstrings describe:
1. `split_into_rules(text)` in `build_index.py`: one passage per rule, with rule_id, title, text and full_content.
2. `search(question)` in `handbook_search.py`: the TOP_K closest passages, best first, each with a score from 0 to 1.
3. `found_rule_ids(reply, passages)` in `handbook_search.py`: the rule IDs the reply names that the search found, in the order the reply first names them.
</task>

<rules>
- A rule's text runs from the end of its heading to the start of the next heading, so no rule swallows the next one.
- The score is 1 minus the cosine distance that Chroma returns, kept between 0 and 1.
- `found_rule_ids()` is plain Python: no AI call. An ID the search didn't find is never returned.
- Don't change the given helpers, the download or the embedding, and keep `chromadb` at 1.5.9 as pinned. If you think a version is wrong, check PyPI rather than your memory.
- Keys stay in `.env`; never print them.
</rules>

<success_criteria>
The module is done when all of these are true, each shown with real output you have just printed:
1. `uv run pytest tests/test_module2.py` passes (the live test is skipped).
2. `uv run build_index.py` ends with "Rules indexed: 12".
3. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, and its citations list only FIN-001 or other rules the reply names.
4. `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099.
5. `uv run check.py` passes every line.
</success_criteria>

<how_we_work>
Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the three functions; suggest anything more at the end in one line instead of building it.
</how_we_work>
```

**Done** — Archived the Module 1 notes and saved the supplied Module 2 starter as commit `e6c90d4`. Set up its locked environment, read the three stubs and locked tests, and drafted the design questions.

**Decision** — Use the installed course snapshot for the workshop. Review the student's answers before drafting requirements.

**Starter evidence** — `uv sync --locked` installed the starter dependencies, including `chromadb==1.5.9`. `uv run --no-sync pytest tests/test_module2.py` reported `6 failed, 1 skipped in 28.14s`, the expected baseline for the unfinished starter.

## Discover requirements, 2026-12-18T10:08:17Z

**Student said**

```
Use the recommended answers and draft the Module 2 requirements.
```

**Done** — Recorded the four recommended answers and drafted the requirements with verification for each behavior.

**Decision** — Use matched rule headings as boundaries, bounded cosine scores in Chroma order, exact retrieved IDs for sources, and the existing error for a missing index. The requirements await student approval.

## Discover execution plan, 2026-12-18T10:11:19Z

**Student said**

```
I approve the Module 2 requirements. Go ahead with the execution plan.
```

**Done** — Drafted the execution plan with the three function bodies, the verification sequence, and the evidence to record.

**Decision** — The student approved the requirements. The execution plan is ready for review.

## Build code generation plan, 2026-12-18T10:12:40Z

**Student said**

```
I approve the Module 2 execution plan. Go ahead with the code generation plan.
```

**Done** — Wrote the checklist for the three function bodies and the offline and live verification steps.

**Decision** — The student approved the execution plan. The code generation plan is ready for review.

## Build code and test run, 2026-12-18T10:13:44Z

**Student said**

```
I approve the Module 2 code generation plan. Go ahead and implement the three functions in FinnacleDesk and run the Module 2 checks.
```

**Decision** — The student approved the code generation plan and authorized implementation and verification.

**Done** — Implemented the three function bodies. The locked tests printed `6 passed, 1 skipped in 6.16s`. The index build printed `Rules indexed: 12`. The meal answer cited FIN-001, the unknown-rule answer had no citations, and `check.py` printed `Results: 8/8 checks passed`.

**Next** — Review the test report and complete the course guide's done checks before Finish.

## Finish, 2026-12-18T10:31:22Z

**Student said**

```
I ran the Module 2 browser checks and approve Finish. Update the G.U.I.D.E. notes, check the staged files for keys, and commit as "Module 2: answers from the handbook".
```

**Done** — Recorded the student's browser-check confirmation and updated the G.U.I.D.E. state.

**Decision** — The student approved Finish and authorized the local commit `Module 2: answers from the handbook` after the staged key scan.

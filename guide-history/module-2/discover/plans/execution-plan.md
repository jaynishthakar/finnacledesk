# Module 2 execution plan

## 1. Connect the three missing pieces

The application edits are limited to `split_into_rules()` in `build_index.py` and `search()` and `found_rule_ids()` in `handbook_search.py`.

1. Split the handbook first so every rule can be embedded and stored as its own passage.
2. Retrieve the closest indexed passages in Chroma's order and turn the returned distances into scores.
3. Check the rule IDs in Gemini's reply against the retrieved passages so the existing handler can show the applicable source cards.

Keep the given download, embedding and storage code, `open_collection()`, `embed_question()`, `handler.py`, `main.py`, `ui/`, and the locked `tests/test_module2.py` intact. Use the locked tests for the main regression checks and small local probes for the missing-index and empty-result paths. Use the starter's pinned `chromadb==1.5.9`.

## 2. Verify the request from lookup to citation

1. Review the diff against the starter to verify the scope. Run `uv run pytest tests/test_module2.py` with the live-marked test skipped. The starter baseline was `6 failed, 1 skipped in 28.14s`. Verify separately that search returns an empty list when an index query finds no passages and surfaces the existing build instruction when the index is missing.
2. Run `uv run build_index.py` and capture `Rules indexed: 12`. Review any changes the build made to the local handbook before staging.
3. Run `uv run ask.py "What is my meal limit?" --as E012` and check that the citations include FIN-001 and contain only retrieved rules named in the reply. Then run `uv run ask.py "What does rule FIN-099 say?" --as E012` and check that FIN-099 is absent from the citations.
4. Run `uv run check.py` and capture every PASS line, including `POST /api/chat`. Record the observed results in `guide-docs/build/test-report.md`.

# Module 2 code generation plan

## Implement the three functions

- [x] In `build_index.py`, use the given `RULE_ID_PATTERN` to find rule headings in handbook order. In `split_into_rules()`, take the rule ID and title from each match and slice the text from the end of that match to the start of the next match. For the final rule, use the end of the handbook. Trim the text and return `rule_id`, `title`, `text` and `full_content`, with the ID and title followed by a blank line and the text. Return an empty list when there are no matched headings.
- [x] In `handbook_search.py`, start `search()` with `open_collection()` so a missing index raises the existing build instruction before an embedding request. Use `embed_question()` to get the query vector. Pass that vector to Chroma as a single query, request up to `TOP_K` matches, and include each match's metadata and distance. Read the result group for that one query and return an empty list when it has no matches.
- [x] Build a passage from each paired metadata record and distance. Copy the rule ID, title, text and source from the metadata. Calculate the score as one minus the cosine distance, bounded to 0–1. Keep Chroma's closest-first order.
- [x] In `found_rule_ids()`, make a set of retrieved IDs and scan the reply with the given `RULE_ID` pattern. Keep exact, case-sensitive matches that appear in the search's passages. Keep each ID once, in the order the reply first names it. This is a local Python check, with no model call.

## Verify the result

- [x] Review the diff against the starter for the three function bodies. Run `uv run pytest tests/test_module2.py` and capture the actual summary with the live-marked test skipped. Check missing-index and empty-result behavior locally without a model request.
- [x] Run `uv run build_index.py` and check for `Rules indexed: 12`. Run `uv run ask.py "What is my meal limit?" --as E012` and check that FIN-001 appears in the citations and every citation refers to a retrieved rule named in the reply. Run `uv run ask.py "What does rule FIN-099 say?" --as E012` and check that FIN-099 is absent from the citations.
- [x] Run `uv run check.py` and capture the status of each check, including the `POST /api/chat` request. Record observed output in `guide-docs/build/test-report.md` for student review.

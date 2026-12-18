# Module 2 design questions

Module 2 adds retrieval-augmented generation (RAG). The desk finds relevant handbook passages before asking Gemini to answer. Fill in each `[Answer]:` line and save this file.

## 1. Where should a handbook passage end?

- **A. Stop at the next heading matched by `RULE_ID_PATTERN`, or at the end of the handbook. Recommended.** The pattern identifies each rule and keeps neighboring rules in separate passages.
- B. Stop at the first blank line.
- C. Keep the next rule's heading in the current passage.
- D. Split after a fixed number of characters.
- Other (please describe).

[Answer]: A. Use the given `RULE_ID_PATTERN` to identify valid rule headings. The passage starts after the matched heading and ends before the next matched heading, or at the end of the handbook. A heading without a valid rule ID starts no new passage.

## 2. How should a Chroma distance become a display score?

- **A. Use one minus the cosine distance, limit the score to 0–1, and keep Chroma's closest-first order. Recommended.** A closer passage gets a higher score, and Chroma has already ranked the results.
- B. Use the distance itself as the score.
- C. Use one minus the distance with no range limit.
- D. Score passages by how many words they share with the question.
- Other (please describe).

[Answer]: A. Use one minus Chroma's cosine distance, limit the score to the range from 0 to 1, and keep Chroma's closest-first order.

## 3. Which rule IDs should the desk show as sources?

- **A. Keep each exact ID once in the order the reply first names it, and only if the retrieved passages include it. Recommended.** Plain Python can check this directly, so an unsupported ID such as FIN-099 never becomes a source card.
- B. Show every rule the search returned.
- C. Show every rule ID the answer names.
- D. Ask Gemini which rules it used.
- Other (please describe).

[Answer]: A. Use exact, case-sensitive rule IDs. Keep each retrieved ID once in the order the reply first names it. Do this in plain Python with no model call.

## 4. How should search distinguish an empty result from a missing index?

- **A. Return an empty list when Chroma finds no passages. Let the existing missing-index error reach the caller. Recommended.** The error tells the caller to build the index, while an empty list means a lookup ran successfully.
- B. Return an empty list for both cases.
- C. Raise the same error for both cases.
- D. Rebuild the index automatically during the search.
- Other (please describe).

[Answer]: A. Return an empty list when an index query finds no passages. If the index is missing, let the error from `open_collection()` reach the caller. Its message tells the caller to run `uv run build_index.py`.

## Assumptions

- The exercise fills three bodies. `split_into_rules()` is in `build_index.py`, and `search()` and `found_rule_ids()` are in `handbook_search.py`.
- The bundled handbook has 12 rules. The starter supplies the download, the Gemini embedding calls, the Chroma storage, and the chat handler. Each search can return up to five passages.
- The locked tests use a temporary Chroma collection and fake embedding values. A real handbook index and live Gemini checks come after the approved implementation.

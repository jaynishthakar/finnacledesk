# Module 2 test report

The application diff changes three function bodies. The splitter keeps each handbook rule in its own passage. Search retrieves the closest passages from Chroma, and the citation filter checks the IDs Gemini names against those passages.

## Locked tests and local probes

`uv run pytest tests/test_module2.py` printed:

```text
6 passed, 1 skipped in 6.16s
```

The skipped case is marked live. Local probes also verified that a missing index gives the build instruction before any embedding request, an empty Chroma query returns no passages, scores stay in 0–1, and cited IDs keep their exact spelling and order of first mention. The splitter returned no passages for text with no rule headings.

## Handbook index

`uv run build_index.py` printed:

```text
Rules indexed: 12
```

The live build downloaded the handbook and stored 12 embeddings in `chroma_data/`. Git reported no diff in the tracked handbook.

## Live replies and citations

- `uv run ask.py "What is my meal limit?" --as E012` began “Your meal limit depends on your grade, as set out in rule FIN-001”. The citations contained only `FIN-001` (Meals), with a similarity score of `0.71`. The reply used `790` tokens and reported `2.26` seconds for the search and generation.
- `uv run ask.py "What does rule FIN-099 say?" --as E012` replied “The provided handbook passages do not contain a rule with the ID FIN-099.” The JSON contained no citations and showed confidence level `unsure`.

The output checks printed:

```text
PASS: meal reply cites FIN-001 and all its citations are named by the reply
PASS: unknown-rule reply has no FIN-099 citation
```

## Setup and chat route

`uv run check.py` passed with UTF-8 console output enabled:

```text
PASS: All .env settings have values
PASS: GET / returns the chat page
PASS: GET /api/employees returns staff list
PASS: POST /api/chat returns reply, steps, usage
PASS: Gemini answers test question
PASS: LangSmith tracing is configured
PASS: handle() returns a reply
PASS: Handbook index exists
Results: 8/8 checks passed
```

The route check used FastAPI's test client. The student browser checks are the next G.U.I.D.E. stop.

# Module 2 requirements

An employee can ask a finance question and open the handbook sources used to answer it. The desk finds relevant passages first and passes them to Gemini. The exercise fills three function bodies and uses the starter's existing download, embedding, storage, and chat wiring.

| Requirement | How to verify it |
| --- | --- |
| **Split the handbook.** Use `RULE_ID_PATTERN` to make one passage per valid rule, 12 in the bundled handbook. Each passage contains its ID, title, trimmed text and `full_content` for embedding. The text stops before the next matched heading, or at the end of the handbook. | The locked splitter tests check all 12 IDs, the meal passage boundary and the embedded text. The live index build must print `Rules indexed: 12`. |
| **Retrieve the closest passages.** Use the supplied embedding and index helpers to return up to five passages in Chroma's closest-first order. Each has its ID, title, text, source and a score of one minus cosine distance, bounded to 0–1. | The locked search tests use a fake embedder and temporary index to verify the best match, ordering and result fields. |
| **Distinguish empty results from a missing index.** A query with no matches returns an empty list. A missing index raises the existing error asking the caller to run `uv run build_index.py`. | Check both paths with an empty result and a missing index, without a live model call. |
| **Ground the source cards.** Return each exact rule ID once, in the order the reply first names it, only if retrieval returned it. Citation filtering runs in Python without a model call. An unsupported ID such as FIN-099 never becomes a source. | The locked tests check duplicates and unsupported IDs. The live CLI meal answer cites FIN-001. Asking about FIN-099 produces no citation for that ID. |

Keep the locked tests, `chromadb==1.5.9` and the given helpers. Keep credentials in `.env` and out of output. Completion requires the locked suite to pass with the live-marked test skipped and every `uv run check.py` check to pass, including `POST /api/chat`.

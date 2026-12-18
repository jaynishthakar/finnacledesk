# Module 1 requirements

An employee can ask FinnacleDesk a question and receive Gemini's reply, token counts and elapsed time. The browser and CLI use the existing handler. The application edit is the body of `call_gemini()`.

| Requirement | How to verify it |
| --- | --- |
| Send the question as `contents` and the system instruction in `GenerateContentConfig`, using the given model and Gemini client. Return the answer text or an empty string if Gemini supplies no text. | The locked tests check the request and reply. Review the empty-text fallback in the function body. |
| Return input, output and total tokens directly from Gemini's `usage_metadata`. If metadata is missing, the existing unexpected-error handler handles it without reporting usage. Preserve the trace decorator. | The locked token test compares every count with the fake response. The live CLI call must print a reply and positive token counts. Review the field mapping and trace decorator in the diff. |
| Retry exceptions from the Gemini request with at most three attempts total. Wait one second before attempt two and two seconds before attempt three. Report elapsed time across attempts and waits. After three failures, raise a short `GeminiAPIError` so the handler can give a friendly reply. | The locked tests verify recovery on a retry, exactly three calls on exhaustion, and a numeric duration. Review the retry settings and timer placement. |
| Use the existing dotenv configuration and read the Gemini key with `os.getenv("GEMINI_API_KEY")`. Keep the key out of logs, error messages and written files. | Review the client setup and the text of the error. The setup check reports whether required settings are present without displaying their values. |

Run `uv run pytest tests/test_module1.py` with the live-marked case skipped, `uv run ask.py "What is FinnacleDesk?" --as E012` with real usage, and `uv run check.py` with every check passing. The last command exercises `POST /api/chat` through FastAPI's test client.

# Module 1 design questions

Fill in each `[Answer]:` line, then tell me when the file is saved. The module prompt already sets the three-attempt limit, the result fields, and where the key comes from.

## 1. Which exceptions from the Gemini call should trigger a retry?

- **A. Retry any exception raised by `generate_content` within the three-attempt limit. Recommended.** The course guide expects this behavior, and its test represents a busy model with an ordinary `RuntimeError`.
- B. Retry only exceptions that specifically indicate the model is busy.
- C. Retry only network connection errors.
- D. Retry errors only when the SDK attaches an HTTP status.
- Other (please describe).

[Answer]: A. Retry any exception raised by the Gemini request. Make three attempts at most in total, waiting one second before attempt two and two seconds before attempt three. If all three fail, raise a short `GeminiAPIError` so the handler can return its friendly reply. Keep credentials and settings out of error messages and logs.

## 2. How should we handle a response with no usage metadata object?

- **A. Read the fields directly and let the existing unexpected-error handler handle a missing object. Recommended.** This follows the Module 1 guide and avoids showing token counts that Gemini never provided.
- B. Treat missing metadata as a failed model attempt and try another request.
- C. Return the text with explicit null values for the token counts.
- D. Raise a dedicated `GeminiAPIError` immediately when metadata is missing.
- Other (please describe).

[Answer]: A. Read the token counts directly from Gemini's `usage_metadata`. Map `prompt_token_count` to `input_tokens`, `candidates_token_count` to `output_tokens`, and `total_token_count` to `total_tokens`. If the metadata object is missing, let the existing unexpected-error handler handle it. Gemini supplies the counts used for LangSmith cost reporting.

## Assumptions for your review

- The application change belongs in the existing `FinnacleDesk` student project, in the body of `call_gemini()`.
- The three attempts include the first call, with one second before attempt two and two seconds before attempt three.
- A response with no text yields an empty string. The duration covers the full operation, including attempts and waits.
- `prompt_token_count`, `candidates_token_count` and `total_token_count` come straight from `usage_metadata`. The existing trace decorator handles the trace. Exhausted attempts raise a short, generic error with no provider details or credentials.
- The existing project configuration supplies credentials for the live checks. The provided fake-client tests run independently of those credentials.

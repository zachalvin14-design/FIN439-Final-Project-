# Guarded Deere qualitative review

## Decision role

`ai_risk_reviewer.py` provides `prepare_evidence()`, `prepare_case()`, `build_prompt()`, `invoke_purdue()`, `validate_response()`, and `evaluate_committee_gate()`. The AI interprets how equipment volumes, farm economics, management's recovery outlook, and financing earnings may interact. It identifies where apparently supportive evidence could conflict with the thesis, which assumptions are weak, and what would resolve uncertainty. Python calculates and verifies the financial mandate, then validates the shape and traceability of the qualitative review. It does not infer the qualitative thesis from numerical thresholds.

Advancement requires a financially eligible, verified, positive direct position within the cap, a valid review with no material unresolved concerns, and a recorded human source check. Missing evidence, stale review, invalid output, a failed request, material concerns, or an analyst challenge holds advancement. The API or manual answer never creates a position, alters the optimizer, or supplies trading authorization. The historical Deere baseline continues to defer. System governance remains REVISE.

## Evidence

[The evidence pack](../data/deere_qualitative_evidence.json) contains project-authored summaries of public filings. The August Form 10-Q and November earnings release cover operating volumes, the agricultural demand cycle, management guidance, and Financial Services spreads and provisions. November observations inform a current qualitative review, while the September DCF retains its original information set. The evidence is attributed to management and should not be treated as corroborated independent research. Required topic coverage and a conservative 120-calendar-day freshness limit apply. Future-dated or stale records, duplicate IDs, invalid sources, and instruction-like evidence cause a hold. No confidential information or portfolio account data are requested. [August Form 10-Q filing date](https://www.sec.gov/Archives/edgar/data/315189/000110465926102213/0001104659-26-102213-index.htm) · [November earnings release](https://www.sec.gov/Archives/edgar/data/315189/000110465926131741/de-ex99d1.htm)

## Purdue API configuration

1. Sign in to [Purdue GenAI Studio](https://genai.rcac.purdue.edu/) with an active Purdue account. Select your avatar, then **Settings → Account → API Keys**. Create and copy a key.
2. Set `GENAI_API_KEY` in the shell that launches Streamlit. On the project's zsh setup, enter it without terminal echo or a literal key in shell history.

   ```zsh
   read -rs 'GENAI_API_KEY?Purdue GenAI Studio API key: '
   export GENAI_API_KEY
   export GENAI_MODEL='gpt-oss:120b'
   .venv/bin/python -m streamlit run app.py --server.address 127.0.0.1
   ```

3. Choose **AI Committee Review → Run Purdue qualitative review**. The app checks the authenticated model list when requested. The default is Purdue's documented vLLM reasoning model. If access differs, choose one of the supported IDs listed in `MODEL_FORMATS` that appears in your account or use the manual route. `.env.example` lists the variable names. Streamlit does not auto-load an `.env` file. Keep the key out of prompts, exports, Git, and screenshots.

The fixed HTTPS origin uses bearer authentication for `GET /api/models` and `POST /api/chat/completions`. The completion sends non-streaming OpenAI-compatible `messages`, with `response_format` for supported vLLM models and `format` for the supported Ollama model. The client rejects redirects and tool calls, limits response size, and handles authentication errors, unavailable models, and timeouts without exposing server error bodies or credentials. Model availability is account-specific. No paid external service or extra Python dependency is required. [Purdue API documentation](https://docs.rcac.purdue.edu/services/genai/api/) · [Hosted model documentation](https://docs.rcac.purdue.edu/services/genai/models/)

## Manual fallback

1. Open **Manual fallback** and copy the exact prompt including case ID, output schema, and evidence.
2. Run it in Purdue GenAI Studio or an AI service explicitly approved for the course. Keep the evidence public and omit keys, account data, and private materials.
3. Enter the service/model label and paste the actual JSON response. Select **Validate pasted AI response**. Pasted responses run through the same validator as Purdue API output. Recreate the prompt after a material input or evidence change.
4. Compare every finding and the synthesis to the original filings. Record your source review or challenge in the app. Export the audit record to an ignored location such as `artifacts/` and complete the applicable fields in [validation and AI use](validation-and-ai-use.md).

## Schema and controls

The JSON object requires a case ID, an echo of the authoritative financial state, review status, thesis assessment, findings, recommended gate, human follow-up, and reconsideration conditions. Each finding specifies a topic, a kind, a materiality flag, a qualitative claim, and citations containing an approved ID and a verbatim supporting passage from the supplied summary. The validator enforces topic coverage, allowed values, exact field sets, a conclusion consistent with the findings, and restrictions on numeric claims and trade or authority language. Malformed JSON, duplicate keys, unsupported IDs, or mismatched passages are rejected. Evidence is passed as quoted data and obvious instruction attempts are quarantined. The app sends no tools and does not execute returned text.

Rules for quantities, trade language, and injection patterns are conservative heuristics. A matching citation does not prove the claim is true or complete. Human confirmation must cover the argument as well as its sources. An analyst challenge blocks advancement. A fingerprint binds review to financial inputs, engine revision, date, evidence and schema. The UI records the exact prompt, raw model content, timestamp and origin, validation outcome, and any human input. The record is session-local until exported. Do not treat synthetic records as live evidence.

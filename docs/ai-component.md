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

Each run makes one model-access check and up to three completion requests, with a 45-second network timeout per request. After a validation failure, Purdue receives the same authoritative case, schema, and evidence plus the local validation diagnostic and a request for a complete corrected JSON response. Rejected model text stays in the audit and does not enter a corrective prompt. The app independently validates each correction and stops after the first valid response, any service failure, or exhaustion of the correction limit. The manual fallback is available when the API review fails.

### Repeat the Purdue review

1. From the repository root, use the zsh setup above to enter your key without echo, select `gpt-oss:120b`, and start Streamlit. Open the local URL it prints.
2. Select **AI Committee Review**. Check the submitted evidence and resolve any freshness or coverage warnings using current public-source evidence. Leave the financial inputs and policy at the baseline settings when repeating the historical case.
3. Select **Run Purdue qualitative review**. Check the model label, receipt time, **Automated validation status**, and **Purdue completion attempts**. Expand **Purdue attempt history** to inspect prior results. Download the **review audit record** to a new file under `artifacts/` so you can retain each run and preserve both December 8 exports.
4. For a validated response, independently compare every finding and the synthesis with the original filings. Write your own reasoning under **Your evidence check or independent challenge**, select **Claims supported** or **Challenge raised**, and click **Record human review**. Download the updated audit to a separate file. Use the student challenge template to document the original issue and any corrected interpretation or response. [Challenge template](validation-and-ai-use.md)

## Manual fallback

1. Open **Manual fallback** and copy the exact prompt including case ID, output schema, and evidence.
2. Run it in Purdue GenAI Studio or an AI service explicitly approved for the course. Keep the evidence public and omit keys, account data, and private materials.
3. Enter the service/model label and paste the actual JSON response. Select **Validate pasted AI response**. Pasted responses run through the same validator as Purdue API output. Recreate the prompt after a material input or evidence change.
4. Compare every finding and the synthesis to the original filings. Record your source review or challenge in the app. Export the audit record to an ignored location such as `artifacts/` and complete the applicable fields in [validation and AI use](validation-and-ai-use.md).

## Schema and controls

The JSON object requires a case ID, an echo of the authoritative financial state, review status, thesis assessment, findings, recommended gate, human follow-up, and reconsideration conditions. Each finding specifies a topic, a kind, a materiality flag, a qualitative claim, and citations containing an approved ID and a verbatim supporting passage from the supplied summary. The validator enforces topic coverage, allowed values, exact field sets, a conclusion consistent with the findings, and restrictions on numeric claims and trade or authority language. Malformed JSON, duplicate keys, unsupported IDs, or mismatched passages are rejected. Evidence is passed as quoted data and obvious instruction attempts are quarantined. The app sends no tools and does not execute returned text.

The prompt derives the eligible IDs for each topic from the submitted evidence. The bundled mapping is `operations` → `DE-OPS`, `financial_services` → `DE-FINANCE`, `management_assumptions` → `DE-OUTLOOK`, and `cycle` → `DE-CYCLE` or `DE-CYCLE-UPDATE`. Every finding requires at least one citation for its own topic. Cross-topic citations can supplement that citation. The prompt asks the model to check each finding before returning JSON, and the local validator enforces the requirement for both review routes.

The schema specifies nonempty bounded arrays and text length constraints. Local checks still enforce trimmed text, verbatim citation passages, same-topic citations, and all financial and governance rules. A missing-evidence finding cites existing evidence and explains what it leaves unresolved. The prompt asks the model to distinguish historical observations from later outlook and to label inferred causal relationships.

Rules for quantities, trade language, and injection patterns are conservative heuristics. A matching citation does not prove the claim is true or complete. Human confirmation must cover the argument as well as its sources. An analyst challenge blocks advancement. A fingerprint binds review to financial inputs, engine revision, date, evidence and schema. The UI records the exact prompt, raw model content, timestamp and origin, validation outcome, and any human input. The record is session-local until exported. Do not treat synthetic records as live evidence.

New audit exports keep the existing fields, with `exact_prompt` and `original_review` describing the initial completion. Each entry in `attempts` holds the exact completion prompt and its review record, including raw model text, model, timestamp, status, and diagnostics. A failed request has no raw model text, and text reflecting the configured credential is withheld. `final_review` identifies the result used by the committee gate. `prior_reviews` preserves earlier runs from the current session when the user reruns Purdue or submits a manual review. Single-attempt exports from before the refinement remain unchanged.

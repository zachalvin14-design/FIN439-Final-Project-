# Guarded Deere qualitative review

## Decision role

The AI interprets how equipment volumes, farm economics, management's recovery outlook, and financing earnings may interact. It identifies which assumptions are weak, what evidence the thesis relies on, and what would resolve uncertainty. Python calculates and verifies the financial mandate, validates the structure and traceability of the qualitative research, and derives the qualitative gate from the findings. The student checks whether the original sources support the analysis in context. The human committee retains approval authority.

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
3. Select **Run Purdue qualitative review**. Check the model label, response contract v2, **Automated validation status**, **Python-derived qualitative gate**, and **Purdue completion attempts**. Expand **Purdue attempt history** to inspect prior results. Download the **review audit record** to a new file under `artifacts/` so you can retain the run and preserve all three December 8 exports.
4. For a validated response, independently compare every finding and the synthesis with the original filings. Write your own reasoning under **Your evidence check or independent challenge**, select **Claims supported** or **Challenge raised**, and click **Record human review**. Download the updated audit to a separate file. Use the student challenge template to document the original issue and any corrected interpretation or response. [Challenge template](validation-and-ai-use.md)

## Manual fallback

1. Open **Manual fallback** and copy the exact prompt including case ID, output schema, and evidence.
2. Run it in Purdue GenAI Studio or an AI service explicitly approved for the course. Keep the evidence public and omit keys, account data, and private materials.
3. Enter the service/model label and paste the actual JSON response. Select **Validate pasted AI response**. Pasted responses run through the same validator as Purdue API output. Recreate the prompt after a material input or evidence change.
4. Compare every finding and the synthesis to the original filings. Record your source review or challenge in the app. Export the audit record to an ignored location such as `artifacts/` and complete the applicable fields in [validation and AI use](validation-and-ai-use.md).

## Schema and controls

Response contract v2 requires a case ID, an echo of the authoritative financial state, a thesis assessment, findings, human follow-up, and reconsideration conditions. Each finding specifies a topic, kind, materiality flag, qualitative claim, and citations containing an approved ID and a verbatim supporting passage. The validator enforces topic coverage, allowed values, exact field sets, and restrictions on numeric claims and trade or authority language. Malformed JSON, duplicate keys, unsupported IDs, and mismatched passages are rejected. Evidence is passed as quoted data and obvious instruction attempts are quarantined. The app sends no tools and does not execute returned text.

Python derives `insufficient_evidence` for a material evidence gap, even when material risks also appear. Otherwise a material risk, contradiction, or unsupported assumption produces `material_concerns`. Valid findings without such concerns produce `no_material_concerns`. A validated review can identify issues that block advancement. A favorable gate still requires a financially eligible positive position and independent source verification before committee consideration.

The December 8 v2 live run validated on its second completion and derived `material_concerns`. A ChatGPT-assisted human chronology challenge then blocked advancement. The response and challenge are preserved in separate exports of the same run. Zachary Alvin completed the student chronology source check and signed the corrected interpretation on December 8, 2026. The archived gate remains blocked. Independent financial verification is separate and remains open. [Signed worksheet](ai-challenge-review-worksheet.md) [Evidence index](../evidence/ai_reviews/README.md)

The prompt derives the eligible IDs for each topic from the submitted evidence. The bundled mapping is `operations` → `DE-OPS`, `financial_services` → `DE-FINANCE`, `management_assumptions` → `DE-OUTLOOK`, and `cycle` → `DE-CYCLE` or `DE-CYCLE-UPDATE`. Every finding requires at least one citation for its own topic. Cross-topic citations can supplement that citation. The prompt asks the model to check each finding before returning JSON, and the local validator enforces the requirement for both review routes.

The schema specifies nonempty bounded arrays and text length constraints. Local checks still enforce trimmed text, verbatim citation passages, same-topic citations, and all financial and governance rules. A missing-evidence finding cites existing evidence and explains what it leaves unresolved. The prompt asks the model to label inferred causal relationships and distinguish historical observations from forecasts. Genuine contradictions require incompatible claims about a comparable period, measure and scope. Citation diagnostics identify the affected finding and give allowed same-topic evidence IDs where applicable.

Rules for quantities, trade language, and injection patterns are conservative heuristics. A matching citation does not prove the claim is true or complete. Human confirmation must cover the argument as well as its sources. An analyst challenge blocks advancement. A fingerprint binds review to financial inputs, engine revision, date, evidence and schema. The UI records the exact prompt, raw model content, timestamp and origin, validation outcome, and any human input. The record is session-local until exported. Do not treat synthetic records as live evidence.

New audit exports keep the existing fields, with `exact_prompt` and `original_review` describing the initial completion. Each attempt records the prompt, contract version, raw response, model, timestamp, and validation status and diagnostics. Accepted attempts record the validated model data in `output` and the Python result in `classification`. The top-level financial eligibility and human verification fields describe the submitted case and its source review. `final_review` identifies the result used by the committee gate. `prior_reviews` preserves earlier runs from the session. Failed requests have no raw model text, and text reflecting the configured credential is withheld. Legacy exports retain their original statuses and fields. Their recorded version is implicit in the original prompt schema.

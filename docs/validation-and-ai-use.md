OpenAI ChatGPT and Codex assisted with development, source research, debugging, prediction preparation, documentation, validation and drafting. Purdue GenAI Studio supplied the historical qualitative review. The analysis and decisions remain the student's responsibility. For education, not investment advice.

# Validation and AI use

[Financial validation](#financial-and-technical-validation) · [Guarded AI review](#guarded-ai-component) · [Locked Changed-Input Record](#locked-changed-input-record) · [Open validation actions](#limitations-and-open-actions)

## Financial and technical validation

The application reuses the Project 1 Deere forecast, DCF and bridge and Project 2 portfolio optimization, stress and mandate logic. Python deterministically computes WACC, cash flows, scenario values and the effective allocation bound. The minimum-variance optimizer applies the bound with the mandate. Source reconciliation distinguishes reported, derived and assumed values, with a September 1, 2026 historical valuation cutoff. The November outlook belongs to the later qualitative case. [Provenance](reuse-and-provenance.md) · [Historical source map](../corporate/source_map.csv) · [Financial source verification](financial-source-verification.md)

| Highest-risk claim | Test and result |
|---|---|
| DCF and portfolio arithmetic | Corporate tests cover forecast articulation, bridge, terminal boundaries and repeatability. A closed-form synthetic two-asset solution benchmarks the optimizer. [Corporate tests](../corporate/test_model.py) · [Known-answer tests](../tests/test_public_financial_validation.py) |
| Unsafe input handling | Public tests exercise nonfinite valuations, invalid covariance, infeasible constraints, missing Deere risk, freshness and point-in-time vintage selection. A dashboard regression keeps a positive permitted cap visible while reporting actual weight unavailable when infeasible. [Financial tests](../tests/test_public_financial_validation.py) · [Dashboard tests](../tests/test_dashboard.py) |
| Cross-component contradiction and binding handoff | At a synthetic 11% return floor, attractive Deere valuation still leaves the portfolio infeasible. A separate 9.2% fixture shows a qualifying valuation can change an infeasible portfolio into a feasible one with a positive Deere weight. The historical run did not produce that response. [Integration tests](../tests/test_integration.py) |
| AI reliability and separation | Mocked tests cover wrong case, bad citations, unsupported claims, correction bounds, manual fallback, and human challenge blocking. A favorable AI review cannot clear a financial block. [AI tests](../tests/test_ai_risk_reviewer.py) |
| Reproducibility | 141 local and 112 public tests passed. The public clone supported two fresh environments, including a cache-free install, HTTP 200 root and health checks, and six-section AppTest. These are AI-assisted technical checks. [Clean-checkout record](clean-checkout-validation.md) · [Blank independent cold-run record](independent-cold-run-guide.md) |

## Guarded AI component

The optional qualitative layer reads management outlooks and risk language in context, proposes interpretations of evidence, and can hold an otherwise viable proposal. The deterministic engine computes financial outputs from structured inputs. It cannot interpret whether narrative evidence supports a claim. The model's output does not write financial inputs, authorize trading or change an allocation.

- [`ai_risk_reviewer.py`](../ai_risk_reviewer.py) · `invoke_purdue()` uses `_request()` for model discovery and the completion request. `prepare_evidence()` checks dates, approved sources and topic coverage. `prepare_case()` binds evidence and the financial snapshot. `build_prompt()` prepares the exact request.
- `validate_response()` checks the bounded JSON schema, duplicate fields, case ID, financial-state echo, required topics, allowed evidence IDs, same-topic citations and matching passages. Prose checks reject detectable quantitative or authority overrides. `derive_qualitative_gate()` computes the classification from validated findings. One initial response and up to two corrections are permitted, using validator diagnostics. Outputs and attempts remain auditable.
- [`ai_review_dashboard.py`](../ai_review_dashboard.py) · `render_ai_review()` handles the provider or manual route. If the API fails, capture the exact prompt and pasted actual output and run the same validator. `evaluate_committee_gate()` in the reviewer module requires a valid current case, favorable classification and human source-check note, and blocks outstanding disputes. A positive financial candidate can at most advance for consideration. [Setup and fallback](ai-component.md)

| AI tool and interaction evidence | Material use and disposition |
|---|---|
| OpenAI ChatGPT and Codex, documented development phases | Implementation, debugging, test design, source reconciliation, prediction assistance and writing. The repository does not record every development interaction's model version or time. [Provenance](reuse-and-provenance.md) · [Source-review record](phase-6c-validation.md) |
| Purdue GenAI Studio, `gpt-oss:120b`, December 8, 2026 | Four live runs and seven distinct completions. The first three runs ended without valid output. The fourth correction passed contract v2 and Python derived `material_concerns`. Exact recorded response times, prompts, case details and dispositions are in the exports. [Live audit index](../evidence/ai_reviews/README.md) |
| Archived December challenge and student-approved interpretation | The accepted output treated the August FY2026 weakness and November FY2027 growth outlooks as a material contradiction. These are forecasts with different comparison years. Partial recovery can follow a decline. The archived dispute blocks advancement. The record does not give a separate challenge timestamp. With ChatGPT and Codex assistance in source comparison, reasoning, and drafting, Zachary Alvin accepted recovery uncertainty as a valid concern and rejected the demonstrated-contradiction classification. Zachary Alvin personally checked and confirmed the original passages, fiscal periods, geography, industry units, and comparison bases, then signed the worksheet on December 8, 2026. This completes the student chronology check. Independent financial source and model verification remain open. DEFER, REVISE, and the 0% permitted and actual direct Deere weights are unchanged. [Original challenge export](../evidence/ai_reviews/live_review_human_challenge.json) · [Student-approved interpretation](ai-challenge-review-worksheet.md) |

## Locked Changed-Input Record

**Original prediction and authorship.** Read the [unaltered signed prediction](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/aa1d8d3a890403522d68c405855706cc14be82dc/docs/experiments/LOCKED_PREDICTION.md) at public lock `aa1d8d3a890403522d68c405855706cc14be82dc`. The student reviewed and signed a prediction prepared with disclosed generative AI assistance and reported an instructor exception. AI-off authorship is not established. The original instructor approval and whether the exception applies to the official requirement and rubric remain unverified. The locked wording is preserved. [Permanent lock commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc)

**Sequence and treatment.** The lock was verified on public GitHub before the recorded run at 19:32:22 UTC on December 8, 2026. `Valuation.price` changed from **$676.08 to $540.86 per Deere share**. The assessment date stayed September 1, 2026. The DCF, WACC, source flags and dates, risk-data availability, portfolio, policies and solver settings were fixed. Execution was deterministic with AI off and no prior qualitative clearance. [Protocol](experiments/REFERENCE_PRICE_EXPERIMENT.md) · [Runbook](experiments/REFERENCE_PRICE_RUNBOOK.md)

| Predicted effect | Actual effect |
|---|---|
| Intrinsic values, WACC and policy ceiling fixed | Exact equality across cases. |
| Valuation gaps and margin improve, downside loss declines | Downside, base and upside gaps improved 7.36, 10.50 and 12.78 percentage points. Margin improved 47.62 points. Downside loss fell 7.36 points. |
| Deere remains blocked with zero cap and actual weight | `Evidence required`, both valuation thresholds still failed, compatible risk data absent, and cap and actual weight both zero. |
| Portfolio and mandate unchanged | All weights, modeled return, volatility, reserve and passing mandate unchanged. |
| Decisions and qualitative status unchanged | DEFER, REVISE and AI off in both cases. |

The published assessment confirmed all eight grouped predictions. It documents the exact outputs and terminology, with no binding historical allocation change. [Published results commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622) · [Raw JSON](experiments/reference-price-results/results.json) · [Prediction-by-prediction comparison](experiments/reference-price-results/ANALYSIS.md)

## Student financial acceptance

Zachary Alvin accepted the educational financial methodology, assumptions, and DEFER / REVISE rationale with disclosed ChatGPT and Codex assistance. He also accepted the preserved locked record and its published results. Both modeled direct Deere weights remain 0.00%. Uncompleted student source checks, independent financial validation, and real-world authorization remain separate. [Student acceptance](student-financial-assumption-acceptance.md)

The acceptance documentation was checked with credentials excluded. The development suite passed **142 tests** and the publicly reproducible subset passed **113 tests**. The original lock, published experiment, and archived AI exports were preserved.

## Limitations and open actions

Stale archived evidence, forecast amortization scope, terminal concentration, finance bridge and share proxy, and unavailable compatible Deere risk inputs limit live decision use. Portfolio inputs are illustrative. A citation match establishes traceability. The student personally verified the chronology against the original sources and signed the AI-assisted disposition. The archived gate remains blocked. Independent financial review, an independent human cold run, and browser acceptance remain open. [Model assumptions](model-assumption-review.md) · [Independent financial checklist](independent-financial-review-checklist.md) · [Student completion checklist](final-student-checklist.md)

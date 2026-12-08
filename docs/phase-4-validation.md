# Phase 4 validation

**Subsequent status.** This historical phase report records the status at its checkpoint. Zachary Alvin personally verified and signed the chronology correction on December 8, 2026. The archived advancement status remains blocked, and independent financial verification remains open. [Signed worksheet](ai-challenge-review-worksheet.md)

December 7, 2026 · macOS arm64 · Python 3.9.6 · existing pinned environment

Purdue documentation confirms the fixed chat completions and model-discovery endpoints, bearer authentication, and backend-specific schema options. No `GENAI_API_KEY` was available in the application environment. No live provider call or genuine AI response is claimed. The bundled evidence pack contained five accepted records at validation time. The samples in the tests are synthetic and HTTP transport is mocked.

| Executed check | Exit | Result |
|---|---:|---|
| `.venv/bin/python -m pytest -q` | 0 | 100 passed, including the prior financial and dashboard tests, guarded reviewer cases, mocked HTTP cases, and manual AppTest workflow. |
| `.venv/bin/python -m pip check` | 0 | No broken requirements found. |
| `.venv/bin/python -m streamlit run app.py --server.headless true --server.address 127.0.0.1 --server.port 8508` | Running at verification | Root HTTP 200 with Streamlit HTML. Health HTTP 200 with `ok`. |
| `.venv/bin/python -m unittest -q corporate.test_model` | 0 | Seven original corporate regression cases passed. |
| Publication-files-only temporary export, `python -m pytest -q` | 0 | 71 passed across 44 proposed publication files. The export used the existing pinned interpreter without private course fixtures, credentials or Git metadata. |
| Standalone `python -m corporate.deere_project --out artifacts/deere` | 0 | WACC and all three previously validated valuations reproduced. |

## Guardrails exercised

- A valid synthetic review advances a financially eligible proposal only after a human evidence check. An equally valid material-concern review holds the same financial proposal. A favorable review leaves the historical zero allocation intact.
- Malformed or duplicate-field JSON, unknown IDs, unmatched passages, missing topics, fabricated quantitative prose, out-of-schema weights, trade language, and contradictions with authoritative financial status or the response's own findings are rejected.
- Missing, stale, future-dated, or instruction-like source records block the provider request. Changes to financial policy and source evidence invalidate prior review clearance.
- Mocked Purdue requests verify account model discovery, the documented completion endpoint and schema format, safe authentication and timeout handling, and model-unavailable status. A reflected test credential was withheld.
- AppTest exercises paste, validation, human source attestation, the historical financial block, and invalidation across views. No test response is a record of an actual provider call.

The unchanged historical baseline is $676.08 close, 9.6705% WACC, $198.964133 downside, $283.933593 base, and $345.505870 upside per share. The illustrative portfolio retains 6.50% expected annual return, 8.67% annual volatility, 22.18% Treasury reserve, and 0% permitted and proposed direct Deere. The investment action remains defer and system governance remains REVISE.

The publication scan found no credential-pattern matches or restricted source-project folders in the proposed files. The evidence pack contains project-authored paraphrases of public filings. Original Project 2 remained clean at `b1e5b403030c392579014af3559a70e517b27eec` and all nine recorded Project 1 hashes matched. Source entailment, live API verification, independent validation, and the [student-authored challenge](validation-and-ai-use.md) remain pending. The formal Locked Changed-Input experiment was untouched.

## December 8 live API validation and prompt refinement

Purdue GenAI Studio returned a genuine response from `gpt-oss:120b` at 17:13 UTC. The [original audit export](../evidence/ai_reviews/live_review_rejected.json) preserves the exact prompt, model response, financial snapshot and governance outcome. The export was checked for credentials, sensitive information and restricted course material before inclusion. The original bytes were preserved.

The successful API connection produced a response, and automated output validation rejected it with **“Each finding needs a citation for its own topic.”**

| Finding topic and kind | Citations returned | Missing topic citation |
|---|---|---|
| `management_assumptions` · `unsupported_assumption` | `DE-OPS`, `DE-FINANCE` | `DE-OUTLOOK` |
| `operations` · `missing_evidence` | `DE-OUTLOOK` | `DE-OPS` |

The cited passages appeared in the supplied summaries. The validator applies the topic rule to each finding individually and stops at the first failure. Inspection of the full response identified both mismatches. The committee gate recorded `Invalid AI output` and `can_advance: false`. The historical proposal was also financially blocked, with a zero direct Deere cap and weight.

The shared API and manual prompt now derives the topic-to-evidence mapping from the submitted evidence, states the per-finding citation rule, and asks the model to check its citations, passages, coverage, echoed fields, and gate consistency before returning JSON. The validator and committee rules remain in force. Synthetic regression cases cover both reported mismatches and confirm that each response passes automated validation once the required same-topic citation is added, while the unresolved concerns still hold advancement. The financial-block regression confirms that favorable qualitative output and a synthetic human attestation leave a financially blocked proposal blocked. These tests and the replay of the exported response are local checks.

The refinement passed all 103 local tests and all seven original Deere regression cases. Dependency checks passed. A 45-file standalone export passed 74 tests and ran the Deere CLI successfully with the existing pinned environment. The dashboard baseline assertions reconfirmed the three scenario values, the zero direct Deere cap and weight, the passing portfolio mandate, the defer decision, and the REVISE governance recommendation.

## Second December 8 live response and bounded correction

A second genuine Purdue `gpt-oss:120b` completion arrived at 17:27 UTC. Its first six findings each had a same-topic citation. The seventh finding, `cycle` · `missing_evidence`, had an empty `citations` array. Local replay reproduced **“response.findings[6].citations: expected a nonempty bounded list.”** The export records a blocked committee gate. Both original exports were checked for credentials, sensitive information and restricted course material, and their bytes were preserved. [Second live audit](../evidence/ai_reviews/live_review_rejected_attempt_2.json)

The empty array motivated explicit prompt and schema requirements for every citation array and a bounded correction loop. Each API run allows one initial completion and up to two corrections after local validation failure. Corrections receive only application-generated diagnostics and the original evidence and requirements. Each result goes through the strict local validator. The run stops on the first valid result or service failure, and the committee gate remains blocked after exhausted corrections. The dashboard and download retain rejected completions and their diagnostics. The automated correction tests use mocked transport.

Two observations from inspecting the second response warrant independent student verification.

- The reconsideration conditions suggest that narrowing financing spreads could support reassessing recovery, although the supplied finance evidence identifies narrower spreads as contributing to weaker financing earnings.
- A risk finding asserts that reduced equipment shipments directly shrink the financing portfolio. The cited operating and finance summaries describe co-occurring conditions and do not establish that causal relationship.

These are implementation-review observations. The student-authored source check and challenge fields remain pending.

The reliability refinement passed 109 local tests, including dashboard checks for attempt history, manual fallback and human verification. The 46-file standalone export passed 80 tests and reproduced the Deere CLI valuation with the existing pinned environment. All seven original Deere regression cases and dependency checks passed. The historical DCF, illustrative portfolio results, financial block, investment deferral and REVISE governance recommendation were reconfirmed.

## Third December 8 live run and deterministic governance

The third run returned three `gpt-oss:120b` completions. The initial response included a `cycle` finding citing only `DE-OUTLOOK` and an `operations` finding citing only `DE-OUTLOOK`. The original validator stopped at the first mismatch with **“Each finding needs a citation for its own topic.”** Both corrective responses passed the legacy structural and citation checks and included a material `missing_evidence` finding. Both returned `review_status: reviewed` and `recommended_gate: material_concerns`, triggering **“Recommended gate contradicts the findings or review status.”** The legacy rule required `insufficient_evidence` for both fields. Local replay under the original contract reproduced all three recorded rejections. [Third live audit](../evidence/ai_reviews/live_review_rejected_attempt_3.json)

Bounded correction resolved the citation issue in this run, but the model repeated the inconsistent classification after receiving the diagnostic. Contract v2 removes these two redundant fields from the model response. Python derives review status and the qualitative gate after strict validation, with material evidence gaps taking precedence. Corrective requests remain bounded at three total completions and carry local finding indices and permitted IDs when applicable. The dashboard separates validation success, qualitative conclusions, financial eligibility, human source verification and committee advancement.

The third review also treated August historical demand weakness and November forward-looking recovery projections as contradictory. Those statements can coexist because they describe different periods and kinds of evidence. The updated prompt asks for comparable periods, measures and scope before calling claims contradictory. This observation is from implementation review. Citation traceability is checked by Python, while the student verifies factual support, causality and chronology against the original sources.

All three historical exports retained their rejection outcomes and original bytes. The audit review found no credentials, sensitive information or restricted course material.

| Historical export | SHA-256 |
|---|---|
| `live_review_rejected.json` | `2ddc8c91938b8cc5a319e3b189a41a821f10faee45b1eac1ff545a908f737787` |
| `live_review_rejected_attempt_2.json` | `84114703c4e850c1f4a2f03553e36208b1fb829f772836bb8cc9ce07936aebaa` |
| `live_review_rejected_attempt_3.json` | `644f652e4c8168ed9ee9d7978c1c5cff063e33ded00cb7fff12186a7c368e59f` |

The governance refinement passed 119 local tests, including the Streamlit regressions. A 47-file standalone export passed 90 tests and ran the Deere CLI successfully using the existing pinned environment. All seven original Deere regression cases and the dependency check passed. The dashboard reconfirmed 6.50% expected return, 8.67% annual volatility, 22.18% Treasury reserve, a passing portfolio mandate, and a zero direct Deere allocation. The investment action remained DEFER and system governance remained REVISE.

## Validated live run and recorded human challenge

The fourth December 8 live run returned two contract v2 completions from Purdue `gpt-oss:120b`. At 17:49:33 UTC, the first completion failed with **“reconsideration_conditions: quantitative claims are outside the review schema.”** At 17:50:03 UTC, the correction passed automated validation. Python derived `reviewed` and `material_concerns`. The validated export shows human verification pending and committee advancement blocked. [Validated live audit](../evidence/ai_reviews/live_review_validated.json)

The validated response labeled August historical demand weakness and November forward-looking recovery guidance a material contradiction. The disclosures describe different periods and different kinds of claims. The recorded challenge identifies the chronology problem and treats the comparison as uncertainty about recovery timing and magnitude. ChatGPT assisted in drafting the challenge. Independent student source verification remains pending, and the challenge has not been resolved.

The challenged export preserves the same responses, prompts, case, and Python classification. The human verification state changed to **Challenge raised**, and the committee gate changed to **Human challenge pending resolution**, with `can_advance: false`. Neither export changed the financial eligibility state, portfolio constraints, or the zero direct Deere cap and allocation. The validated review did not grant investment approval. [Recorded challenge audit](../evidence/ai_reviews/live_review_human_challenge.json)

Structural validation checks the response shape, required topics, case identity, and financial-state echo. Citation traceability checks that evidence IDs are allowed, match the finding topic and contain the quoted passage. Semantic accuracy requires checking whether the source supports the conclusion in context. Human oversight can challenge that interpretation and block advancement even when automated checks pass.

Local replay reproduced all seven recorded completion outcomes under their respective contracts and all five exported gate states. The security review found no credentials, authorization values, private information, sensitive configuration, or restricted course content in the exports. All five JSON files retain their original bytes. The last two files are separate exports of one live run. [Evidence index and SHA-256 hashes](../evidence/ai_reviews/README.md)

Finalization checks passed 119 local tests, 90 tests in the standalone export using the installed pinned environment, and all seven original Deere regression cases. The standalone Deere CLI reproduced 9.6705% WACC and values of $198.96 downside, $283.93 base, and $345.51 upside per share. Dashboard regressions reconfirmed 6.50% expected annual return, 8.67% annual volatility, 22.18% Treasury reserve, and 0.00% direct Deere. The investment action remained DEFER and system governance remained REVISE. Dependency checks passed. No new live API request or locked changed-input experiment was run during Phase 4 finalization. The formal run was completed and published in Phase 5. [Experiment analysis](experiments/reference-price-results/ANALYSIS.md)

# Submission evidence index

Permanent links pin the audited public file version. The commit column identifies the linked version rather than necessarily the commit that first introduced the artifact. **Pending publication** identifies the current Phase 7C documents or revisions awaiting publication. Repository-relative paths are shown alongside navigable local links. Reviewer materials are blank templates.

## 1. Project foundation and architecture

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [README](../README.md) · `README.md` | Installation, startup, disclosure and public test instructions | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/README.md) | Technical documentation | Published | External human cold run pending |
| [Architecture](architecture.md) · `docs/architecture.md` | Components and runtime flow | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/architecture.md) | Technical design | Published | Read alongside current phase reports |
| [Reuse and provenance](reuse-and-provenance.md) · `docs/reuse-and-provenance.md` | Source projects, fingerprints and publication decisions | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/reuse-and-provenance.md) | Provenance record | Published | Prior local artifacts are separate |
| [Application](../app.py) · `app.py` | Streamlit entry point | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/app.py) | Application code | Published | Manual browser acceptance pending |

## 2. Corporate financial analysis

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Deere engine](../corporate/deere_project.py) · `corporate/deere_project.py` | Forecasts, WACC, DCF and equity bridge | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/corporate/deere_project.py) | Deterministic model | Published | Independent model review pending |
| [Historical adapter](../corporate/historical.py) · `corporate/historical.py` | Loads archived dated inputs and review flags | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/corporate/historical.py) | Deterministic adapter | Published | Source-verification flag remains false |
| [Historical inputs](../corporate/inputs.json) · `corporate/inputs.json` | Historical and forecast model inputs | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/corporate/inputs.json) | Mixed reported and modeled inputs | Published | Assumption support and independent checks pending |

## 3. Investment and portfolio analysis

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Portfolio optimizer](../analytics.py) · `analytics.py` | Minimum variance and mandate checks | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/analytics.py) | Deterministic model | Published | Educational inputs and external model review |
| [Stress engine](../stress.py) · `stress.py` | Active constraints, scenarios and turnover costs | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/stress.py) | Modeled stress diagnostics | Published | Illustrative results |
| [Portfolio assumptions](model-assumption-review.md) · `docs/model-assumption-review.md` | One-year sleeves, covariance, duration and constraints | [e477f89](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/e477f89d41d97722855918f07fab418c4267294d/docs/model-assumption-review.md) | AI-assisted model review | Published | Compatible verified Deere risk inputs unavailable |

## 4. Corporate-to-investment integration

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Financial gate](../integration.py) · `integration.py` | Converts corporate evidence and risk inputs into a hard allocation bound | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/integration.py) | Deterministic integration | Published | Missing Deere risk forces a zero cap |
| [Handoff explanation](financial-integration.md) · `docs/financial-integration.md` | Valuation, allocation and decision flow | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/financial-integration.md) | Technical design | Published | Synthetic and historical evidence serve different purposes |

## 5. Financial assumptions and source provenance

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Policy and assumptions](financial-assumptions.md) · `docs/financial-assumptions.md` | Portfolio and valuation assumptions | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/financial-assumptions.md) | Policy documentation | Published | Illustrative and historical inputs |
| [Source registry](../corporate/sources.json) · `corporate/sources.json` | Source dates and filing references | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/corporate/sources.json) | Source inventory | Published | Human source verification pending |
| [Field-level source map](../corporate/source_map.csv) · `corporate/source_map.csv` | Historical data traceability | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/corporate/source_map.csv) | Input provenance | Published | Read with reconciliation exceptions |
| [Financial source verification](financial-source-verification.md) · `docs/financial-source-verification.md` | Source tie-outs and forecast discrepancies | [e477f89](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/e477f89d41d97722855918f07fab418c4267294d/docs/financial-source-verification.md) | AI-assisted reconciliation | Published | Independent source sign-off pending |
| [Model assumption review](model-assumption-review.md) · `docs/model-assumption-review.md` | WACC, DCF, bridge and portfolio assumptions | [e477f89](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/e477f89d41d97722855918f07fab418c4267294d/docs/model-assumption-review.md) | AI-assisted model review | Published | Amortization scope and broader model review pending |

## 6. Guarded AI committee review

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Reviewer implementation](../ai_risk_reviewer.py) · `ai_risk_reviewer.py` | Evidence binding, local validation and bounded correction | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/ai_risk_reviewer.py) | Guarded AI implementation | Published | Automated traceability does not establish entailment |
| [Review workflow](ai-component.md) · `docs/ai-component.md` | Provider, fallback and human gate | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/ai-component.md) | Governance documentation | Published | Live review separate from formal experiment |
| [Live evidence index](../evidence/ai_reviews/README.md) · `evidence/ai_reviews/README.md` | Four live runs, seven distinct completions, export hashes | [65a84f5](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/README.md) | Preserved AI evidence | Published | Independent checks and disposition pending |
| [Original rejected export](../evidence/ai_reviews/live_review_rejected.json) · `evidence/ai_reviews/live_review_rejected.json` | Same-topic citation failure | [65a84f5](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/live_review_rejected.json) | Archived live output | Rejected | No clearance |
| [Second rejected export](../evidence/ai_reviews/live_review_rejected_attempt_2.json) · `evidence/ai_reviews/live_review_rejected_attempt_2.json` | Empty citation array | [65a84f5](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/live_review_rejected_attempt_2.json) | Archived live output | Rejected | No clearance |
| [Third rejected export](../evidence/ai_reviews/live_review_rejected_attempt_3.json) · `evidence/ai_reviews/live_review_rejected_attempt_3.json` | Bounded corrections failed validation | [65a84f5](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/live_review_rejected_attempt_3.json) | Archived live output | Rejected | No clearance |
| [Validated export](../evidence/ai_reviews/live_review_validated.json) · `evidence/ai_reviews/live_review_validated.json` | Corrected v2 response with material concerns | [65a84f5](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/live_review_validated.json) | Archived live output | Validated structure | No advancement |
| [Challenged export](../evidence/ai_reviews/live_review_human_challenge.json) · `evidence/ai_reviews/live_review_human_challenge.json` | Preserved chronology dispute | [65a84f5](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/live_review_human_challenge.json) | Archived human challenge with disclosed AI drafting help | Unresolved | Student verification and disposition pending |
| [Chronology worksheet](ai-challenge-review-worksheet.md) · `docs/ai-challenge-review-worksheet.md` | Original outlooks and blank student fields | [66f4bb4](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/ai-challenge-review-worksheet.md) | Review preparation | Prepared | Student must verify, date and sign |

## 7. Locked changed-input prediction

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Locked prediction](experiments/LOCKED_PREDICTION.md) · `docs/experiments/LOCKED_PREDICTION.md` | Public pre-run record with student attestation | [aa1d8d3](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/aa1d8d3a890403522d68c405855706cc14be82dc/docs/experiments/LOCKED_PREDICTION.md) | Disclosed AI-assisted prediction | Published before execution | Original instructor exception documentation pending |
| [Experiment specification](experiments/REFERENCE_PRICE_EXPERIMENT.md) · `docs/experiments/REFERENCE_PRICE_EXPERIMENT.md` | Controlled reference-price protocol | [aa1d8d3](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/aa1d8d3a890403522d68c405855706cc14be82dc/docs/experiments/REFERENCE_PRICE_EXPERIMENT.md) | Preregistered method | Published | Historical scope |
| [Execution runbook](experiments/REFERENCE_PRICE_RUNBOOK.md) · `docs/experiments/REFERENCE_PRICE_RUNBOOK.md` | Lock checks and execution procedure | [aa1d8d3](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/aa1d8d3a890403522d68c405855706cc14be82dc/docs/experiments/REFERENCE_PRICE_RUNBOOK.md) | Preregistered method | Published | Formal run already recorded |

## 8. Published experimental results

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Raw results](experiments/reference-price-results/results.json) · `docs/experiments/reference-price-results/results.json` | Exact inputs, outputs and run metadata | [dc6ae46](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/dc6ae4616ea48546716fbdf4d938e4d8069b3622/docs/experiments/reference-price-results/results.json) | Deterministic AI-off output | Published | Historical sensitivity |
| [Comparison](experiments/reference-price-results/comparison.md) · `docs/experiments/reference-price-results/comparison.md` | Baseline and hypothetical outcomes | [dc6ae46](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/dc6ae4616ea48546716fbdf4d938e4d8069b3622/docs/experiments/reference-price-results/comparison.md) | Generated comparison | Published | No binding historical allocation change |
| [Analysis](experiments/reference-price-results/ANALYSIS.md) · `docs/experiments/reference-price-results/ANALYSIS.md` | Prediction assessment and financial implications | [dc6ae46](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/dc6ae4616ea48546716fbdf4d938e4d8069b3622/docs/experiments/reference-price-results/ANALYSIS.md) | AI-assisted post-run analysis | Published | Student judgment remains separate |

## 9. Synthetic integration demonstrations

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Integration tests](../tests/test_integration.py) · `tests/test_integration.py` | Binding feasible-set response, contradiction and missing-risk cases | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/tests/test_integration.py) | Synthetic automated validation | Passing | Fixtures do not establish a historical trade response |

## 10. Automated financial and technical validation

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Corporate regression tests](../corporate/test_model.py) · `corporate/test_model.py` | Forecast, bridge, sensitivity and numerical checks | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/corporate/test_model.py) | Automated validation | Passing | Economic assumptions require human review |
| [Public financial regression tests](../tests/test_public_financial_validation.py) · `tests/test_public_financial_validation.py` | Closed-form benchmark, numerical failures and freshness | [4ba7e6b](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/4ba7e6bc23303b27ec307b89c36551a4ec54a314/tests/test_public_financial_validation.py) | Automated validation | Passing | Synthetic inputs |
| [Dashboard tests](../tests/test_dashboard.py) · `tests/test_dashboard.py` | Six-view rendering, cap display and review labels | [4ba7e6b](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/4ba7e6bc23303b27ec307b89c36551a4ec54a314/tests/test_dashboard.py) | Automated AppTest | Passing | Browser visual and accessibility review pending |
| [Reviewer tests](../tests/test_ai_risk_reviewer.py) · `tests/test_ai_risk_reviewer.py` | Validation, fallback, correction and guardrails | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/tests/test_ai_risk_reviewer.py) | Mocked automated tests | Passing | No new provider calls |
| [Phase 6B validation](phase-6b-validation.md) · `docs/phase-6b-validation.md` | 22 added public tests and public versus local scope | [4ba7e6b](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/4ba7e6bc23303b27ec307b89c36551a4ec54a314/docs/phase-6b-validation.md) | Automated validation report | Published | 29 local legacy cases remain outside public distribution |
| [Phase 6C validation](phase-6c-validation.md) · `docs/phase-6c-validation.md` | Source review, preservation and test outcomes | [e477f89](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/e477f89d41d97722855918f07fab418c4267294d/docs/phase-6c-validation.md) | AI-assisted validation report | Published | Independent approval open |

## 11. Clean-checkout reproducibility

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Clean-checkout validation](clean-checkout-validation.md) · `docs/clean-checkout-validation.md` | Fresh public clone, two installs, startup and reproduction | [66f4bb4](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/clean-checkout-validation.md) | AI-assisted clean checkout | Passed | External human cold run is separate |
| [Phase 6D readiness](phase-6d-validation.md) · `docs/phase-6d-validation.md` | Preservation and external review readiness | [66f4bb4](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/phase-6d-validation.md) | Validation report | Published | Human checks remain pending |

## 12. Independent reviewer materials

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Cold-run guide](independent-cold-run-guide.md) · `docs/independent-cold-run-guide.md` | Instructions and blank feedback form | [66f4bb4](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/independent-cold-run-guide.md) | Human review preparation | Prepared | Classmate results and confirmation pending |
| [Financial checklist](independent-financial-review-checklist.md) · `docs/independent-financial-review-checklist.md` | Source, assumption and optimizer review | [66f4bb4](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/independent-financial-review-checklist.md) | Human review preparation | Prepared | Findings and signature blank |
| [Browser checklist](student-dashboard-acceptance.md) · `docs/student-dashboard-acceptance.md` | Six-section desktop and narrow-screen acceptance | [66f4bb4](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/66f4bb450dd2edef6cae2efe3cd043bb6df35278/docs/student-dashboard-acceptance.md) | Student review preparation | Prepared | Manual review pending |

## 13. Committee decision memorandum

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Committee memorandum](committee-decision-memorandum.md) · `docs/committee-decision-memorandum.md` | Decision case, governance and reversal conditions | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/committee-decision-memorandum.md) | AI-assisted draft | Published draft | Student acceptance and committee disposition blank |

## 14. Executive decision brief

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Executive brief](executive-decision-brief.md) · `docs/executive-decision-brief.md` | Concise committee decision summary | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/executive-decision-brief.md) | AI-assisted draft | Published draft | Student acceptance pending |

## 15. AI-use and student-responsibility disclosures

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [AI-use and challenge record](validation-and-ai-use.md) · `docs/validation-and-ai-use.md` | Roles, challenge and verification distinction | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/validation-and-ai-use.md) | Disclosure and procedure | Published | Independent student judgment pending |
| [Prediction attestation](experiments/LOCKED_PREDICTION.md) · `docs/experiments/LOCKED_PREDICTION.md` | Disclosed assistance and student-reported exception | [aa1d8d3](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/aa1d8d3a890403522d68c405855706cc14be82dc/docs/experiments/LOCKED_PREDICTION.md) | Student attestation | Signed for the prediction | Original instructor authorization record outstanding |
| [Memorandum disclosure](committee-decision-memorandum.md) · `docs/committee-decision-memorandum.md` | AI assistance, deterministic finance and student responsibility | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/committee-decision-memorandum.md) | Draft disclosure | Published draft | Repeat appropriate disclosure in videos and launch draft |

## 16. Edition comparison

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Edition comparison](edition-comparison.md) · `docs/edition-comparison.md` | Genuine earlier work, reuse and capstone development | [3ca7f14](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/3ca7f14cc48860021f38c1959558a57d2f32460a/docs/edition-comparison.md) | Provisional comparison | Published provisional | Official requirements and original edition evidence pending |

## 17. Outstanding submission materials

| Artifact and repository path | Purpose | Permanent GitHub link and SHA | Classification | Status | Remaining action or limitation |
|---|---|---|---|---|---|
| [Requirements tracker](capstone-requirements.md) · `docs/capstone-requirements.md` | Current evidence and open actions | Pending publication | Working tracker | Updated locally | Original assignment and detailed rubric pending |
| [Rubric crosswalk](rubric-evidence-crosswalk.md) · `docs/rubric-evidence-crosswalk.md` | Evidence mapped to summarized rubric | [3ca7f14](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/3ca7f14cc48860021f38c1959558a57d2f32460a/docs/rubric-evidence-crosswalk.md) | Provisional crosswalk | Published provisional | Reconcile detailed descriptors |
| [Submission manifest](submission-manifest.md) · `docs/submission-manifest.md` | Submission package and blank final links | Pending publication | Working manifest | Prepared locally | Finalize after human and submission work |
| [Student checklist](final-student-checklist.md) · `docs/final-student-checklist.md` | Owners and evidence for pending work | Pending publication | Completion checklist | Prepared locally | Signatures and completion fields blank |
| [Transcript directory marker](transcripts/.gitkeep) · `docs/transcripts/.gitkeep` | Reserved location for corrected transcripts | [53afbda](https://github.com/zachalvin14-design/FIN439-Final-Project-/blob/53afbda5a12267557c26c0f4ae22d90bd31895c8/docs/transcripts/.gitkeep) | Placeholder | Pending | No recordings or transcripts supplied |
| [Video 1 executive overview](video-scripts/video-1-executive-overview.md) · `docs/video-scripts/video-1-executive-overview.md` | Decision problem, valuation and portfolio walkthrough | Pending publication | Provisional script | Drafted | Student review and official instructions pending |
| [Video 2 experiment and validation](video-scripts/video-2-experiment-and-validation.md) · `docs/video-scripts/video-2-experiment-and-validation.md` | Locked results, synthetic tests and reproduction | Pending publication | Provisional script | Drafted | Student review and official instructions pending |
| [Video 3 AI and governance](video-scripts/video-3-ai-and-governance.md) · `docs/video-scripts/video-3-ai-and-governance.md` | AI safeguards, unresolved challenge and reversal triggers | Pending publication | Provisional script | Drafted | Student review and official instructions pending |
| [Recording guide](video-recording-guide.md) · `docs/video-recording-guide.md` | Credential-free setup, evidence cues and quality checks | Pending publication | Recording preparation | Prepared | Actual recordings pending |
| [Transcript preparation](transcripts/README.md) · `docs/transcripts/README.md` | Actual-video transcription and correction workflow | Pending publication | Transcript preparation | Prepared | Corrected transcripts and recording links pending |
| [Launch-post draft](launch-post-draft.md) · `docs/launch-post-draft.md` | Public-facing academic project summary | Pending publication | AI-assisted draft | Unpublished | Student review and official requirements pending |
| [Submission placeholders](submission-manifest.md) · `docs/submission-manifest.md` | Blank links for pending submission artifacts | Pending publication | Placeholder | Pending | Confirm final links and record Brightspace receipt |

[Permanent prediction lock](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Permanent results commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622)

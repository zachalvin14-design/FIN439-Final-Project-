# Official FIN 439 rubric-to-evidence crosswalk

The descriptors below are the official decision-ready criteria supplied for the capstone. This is an evidence audit, with open items identified. The category weights total 400 points. No grade is assigned.

## Problem definition and decision usefulness — 60 points

> Intended user, action, horizon, constraints, Edition A/B boundary, and committee ask are explicit; analysis changes a real decision.

- **User, action, horizon, constraints, and ask.** The memo identifies the Investment and Model Governance Committee, a one-year direct Deere decision, the historical multi-year DCF, and the long-only, fully invested portfolio with return, reserve and candidate constraints. It requests DEFER and separately REVISE, with reversal conditions. The executive view exposes the computed action and governance status. [Decision memo](decision-memo.md) · [Application](../app.py) · [Policy](../integration.py)
- **Edition boundary and decision evidence.** The preserved Costco plan is earlier work at a different scope. The Deere and portfolio reuse and AI-assisted capstone development are disclosed. The historical case constrains modeled exposure to zero; the synthetic case changes feasibility. No implemented trade or authorized real allocation is evidenced. [Edition boundary](edition-comparison.md) · [Reuse](reuse-and-provenance.md) · [Integration tests](../tests/test_integration.py)
- **Highest-impact action.** Confirm the genuine edition boundary. The student accepted the academic decision and reversal conditions. [Acceptance record](student-financial-assumption-acceptance.md)

## Data integrity and traceability — 60 points

> Material inputs have source, as-of date, definitions, transformations, exclusions, and reproducible lineage; revisions, licensing, and privacy are handled.

- **Source, as-of and definitions.** The source inventory and field map link filing observations to the September 1, 2026 valuation, with separate later review evidence. The source review distinguishes reported, derived and forecast values. [Sources](../corporate/sources.json) · [Field map](../corporate/source_map.csv) · [Source verification](financial-source-verification.md)
- **Transformations, exclusions and lineage.** The tie-out documents working capital, aggregation, proxy shares and bridge scope. The historical adapter and results metadata connect inputs to the pinned run. The review uses summary evidence by case. Phase 2 replaced restricted fixture assumptions and local fixtures remain excluded. [Historical loader](../corporate/historical.py) · [Raw results](experiments/reference-price-results/results.json) · [Provenance](reuse-and-provenance.md)
- **Revisions, licensing and privacy.** Source/input fingerprints and Git revisions are traceable. Ignore rules and credential-free setup support privacy. Redistribution permissions and independent source sign-off still need review. [Ignore rules](../.gitignore) · [Validation and AI use](validation-and-ai-use.md)
- **Highest-impact action.** Have a reviewer document original-source ties and material exceptions, then confirm sharing rights for any additional artifacts.

## Financial soundness and judgment — 80 points

> Conventions, units, bridges, benchmarks, constraints, and scenarios are correct; recommendation is a defensible range/action with risks and reversal triggers.

- **Conventions, units and bridges.** The DCF uses a historical close, dated USD cash flows, WACC and separate finance equity, with per-share outputs and defined valuation denominators. Forecast amortization scope, cash and debt perimeter, finance multiple, and proxy share basis remain material review items. [Financial code](../corporate/deere_project.py) · [Assumption review](model-assumption-review.md) · [Corporate tests](../corporate/test_model.py)
- **Benchmarks, constraints and scenarios.** A closed-form synthetic benchmark checks the optimizer. Portfolio comparisons use illustrative reference allocations. Tests cover feasibility, covariance and cap failure. The archived scenarios and price comparison retain the source cutoff and policy. [Optimizer](../analytics.py) · [Benchmark tests](../tests/test_public_financial_validation.py) · [Results](experiments/reference-price-results/ANALYSIS.md)
- **Defensible action and reversal.** DEFER with zero direct exposure and REVISE for governance. The memo defines margin, downside, risk, feasible positive weight and review gates. Live judgment remains limited by stale evidence and unverified assumptions. [Decision memo](decision-memo.md)
- **Highest-impact action.** Obtain independent economic review of terminal, bridge and amortization assumptions and the one-year risk framework.

## Technical execution and usability — 60 points

> A clean user can reproduce the visible result; architecture and data flow are coherent; errors, credentials, dependencies, and output are handled safely.

- **Reproduction and visible result.** A public clone with two fresh environments, one cache-free, reproduced the financial outputs. Root and health endpoints returned HTTP 200. AppTest exercised six views and the published comparison is readable without an install. [README](../README.md) · [Clean-checkout report](clean-checkout-validation.md) · [Visible result](experiments/reference-price-results/comparison.md)
- **Architecture and safe operations.** Data flows from the valuation adapter to the corporate gate, optimizer, dashboard and optional guarded qualitative review. Tests cover unusable allocations and guard failures. Credential-free startup, ignored secrets, pinned dependencies and preserved outputs support repeatability. [Architecture](architecture.md) · [Lock file](../requirements-lock.txt) · [Dashboard tests](../tests/test_dashboard.py) · [Provider tests](../tests/test_ai_risk_reviewer.py)
- **Open claims and highest-impact action.** Obtain the independent README-only cold run and actual desktop, narrow-screen and keyboard review. AppTest did not establish browser accessibility or platform portability.

## Validation, sensitivity, and reproducibility — 100 points

> Known answers, a complete Locked Changed-Input Record with a human-authored AI-off prediction plus predicted and actual decision effect, robustness and failure tests, AI-output checks, and cold-run evidence target the highest-risk claims; limitations drive action.

- **Known answers and highest-risk failures.** The tracked suite checks WACC/valuation recovery, arithmetic and a closed-form portfolio benchmark. Synthetic tests show attractive value cannot rescue an infeasible mandate and a qualifying bound can change the feasible set. Missing risk, stale and malformed inputs, invalid covariance and bad AI outputs fail safely in tested cases. [Corporate tests](../corporate/test_model.py) · [Integration tests](../tests/test_integration.py) · [Financial tests](../tests/test_public_financial_validation.py) · [AI checks](../tests/test_ai_risk_reviewer.py)
- **Lock, authorship and decision effect.** Original public lock precedes deterministic AI-off execution, with expected and actual DEFER / REVISE retained. Eight grouped predictions confirmed. The preserved prediction was AI-assisted under a student-reported exception. Official AI-off authorship and exception applicability remain unverified. [Original lock](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Published results](experiments/reference-price-results/ANALYSIS.md) · [Validation record](validation-and-ai-use.md)
- **Cold run and limitations driving action.** AI-assisted clean reproduction is recorded; independent human cold run remains open. The student signed the chronology verification on December 8, 2026. The archived gate remains blocked, and the historical zero allocation bounds the decision claims. [Cold-run guide](independent-cold-run-guide.md) · [Chronology worksheet](ai-challenge-review-worksheet.md)
- **Highest-impact action.** Obtain the original instructor exception and clarification of rubric treatment without altering the lock. Collect independent cold-run evidence.

## Professional communication — 40 points

> Memo/deck, README, manifest, transcripts, and three distinct videos are accurate, concise, internally consistent, accessible, and fit their audiences.

- **Memo, README and manifest.** The canonical memo states the committee ask and authority boundary. README separates startup and limitations. The manifest pins published evidence and marks Phase 7D links for post-push checks. Opening disclosures identify AI use. Student acceptance of the educational assessment and rationale is documented, with final submission packaging still open. [Memo](decision-memo.md) · [README](../README.md) · [Manifest](submission-manifest.md)
- **Three distinct videos and transcripts.** Official-topic scripts, live-opening directions, timings and transcript instructions are prepared. Actual recordings, durations, timestamp indices, enabled transcripts and logged-out accessibility are unverified. [Recording guide](video-recording-guide.md) · [Transcript instructions](transcripts/README.md)
- **Highest-impact action.** Review the proposed analysis, record the three face-on-camera videos, correct actual transcripts against playback and evidence, and verify final GitHub and YouTube links before Brightspace submission.

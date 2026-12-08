OpenAI ChatGPT and Codex assisted with project planning, code reuse, development, research, testing, prediction preparation, validation and documentation. Purdue GenAI Studio supplied the guarded qualitative review. ChatGPT assisted in drafting the archived challenge.

The analysis and final decisions are the student's responsibility. This project is for education and is not investment advice. Zachary Alvin accepted the educational financial assumptions and DEFER / REVISE recommendations. Independent financial verification remains open. [Student acceptance](docs/student-financial-assumption-acceptance.md)

# Meridian Integrated Financial Intelligence

**Zachary Alvin** · FIN 439 · Purdue University, Mitchell E. Daniels School of Business

Meridian helps an investment committee assess a direct Deere position within a one-year, long-only portfolio. The historical Deere DCF determines an eligibility gate and a maximum direct allocation. The dashboard reports the investment action and system governance recommendation separately. A favorable, source-checked qualitative review is required before a financially eligible direct position can advance to committee consideration.

The system reuses the Project 1 Deere forecast, DCF and equity bridge and Project 2 portfolio optimization, mandate checks and stress logic. The historical valuation and evidence/risk checks produce the effective Deere allocation bound consumed by the optimizer. [Architecture](docs/architecture.md) · [Reuse and provenance](docs/reuse-and-provenance.md)

## Run locally

Phase 6B was tested with **CPython 3.9.6 on macOS 26.6.2 (Apple silicon, arm64)**. Other Python and operating-system versions have yet to be verified. Use a fresh checkout so the virtual environment and installed packages are independent of earlier project work.

From the repository root, verify the executable reports Python 3.9.6. If `python3.9` is unavailable, check `/usr/bin/python3 --version`. The latter reported 3.9.6 in the tested Apple Command Line Tools environment. Use that path in place of `python3.9` for the setup below only if the version matches.

```sh
python3.9 --version
python3.9 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m pip check
env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
```

Open the loopback URL printed by Streamlit. Use the sidebar to move among the six sections and adjust the illustrative mandate. The financial views use bundled historical data and require no credential. The AI review is optional. For a credential-free cold run, leave the provider and manual submission controls unused.

For a separately authorized Purdue session, configure `GENAI_API_KEY` in the local environment and consult the [supported model and fallback instructions](docs/ai-component.md). Keep real credentials out of commits and recordings. The credential-free command above clears the environment by design.

The default view should show a historical Deere close of **$676.08**, **$283.93** base intrinsic value, and a **0.00%** effective direct Deere cap and actual direct weight. The illustrative gross mandate should pass with **6.50%** expected annual return, about **8.67%** annual volatility, and **22.18%** Treasury reserve. The decision remains **Defer the investment decision**, with **REVISE** system governance. The dashboard checks freshness against the current assessment date, while the completed experiment used September 1, 2026 for both cases.

Run the tracked tests in a clean checkout with a cleared environment:

```sh
env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 .venv/bin/python -m pytest -q -p no:cacheprovider
```

Phase 6B has **112 public tests**. The development checkout has 29 additional ignored legacy cases for a total of 141. Those legacy cases are outside the public distribution. The AI tests use synthetic responses and mocked transport. [Phase 6B validation and test coverage](docs/phase-6b-validation.md)

### Independent cold run

Start with only the public repository URL and the revision to review. Record the revision from `git rev-parse HEAD`, OS, Python version, exact commands, elapsed time, and any first failure. Verify the root page loads, the six sections render, the default values above agree, and the historical results links open. Record desktop and narrow-screen observations, including keyboard navigation, with screenshots if appropriate. Compare your observations with the expected outputs before sharing the reproduction notes. The public experiment evidence already contains the results and can be reviewed as published.

### Known limitations

The corporate snapshot is historical and its sources and material assumptions still need independent review. The four sleeves use educational return and covariance assumptions. Compatible Deere risk inputs are unavailable, and policy reserve eligibility includes a Treasury note sleeve with duration exposure. A feasible illustrative portfolio does not authorize an investment. The student verified and signed the chronology correction on December 8, 2026. The archived advancement gate remains blocked. [Chronology worksheet](docs/ai-challenge-review-worksheet.md)

## Submission navigation

- **Run and verify** · [Startup and public tests](#run-locally) · [Clean-checkout validation](docs/clean-checkout-validation.md) · [Known limitations](#known-limitations)
- **Required written materials** · [Decision memo](docs/decision-memo.md) · [Validation and AI use with locked record](docs/validation-and-ai-use.md) · [Launch-post draft](docs/launch-post.md)
- **Presentation preparation** · [Executive brief](docs/executive-decision-brief.md) · [Official video and transcript guide](docs/video-recording-guide.md)
- **Financial and AI evidence** · [Source reconciliation](docs/financial-source-verification.md) · [Model assumptions](docs/model-assumption-review.md) · [Guarded AI evidence](evidence/ai_reviews/README.md)
- **Locked experiment** · [Permanent prediction](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Published results](docs/experiments/reference-price-results/ANALYSIS.md)
- **Submission package** · [Evidence index](docs/evidence-index.md) · [Working manifest](docs/submission-manifest.md) · [Official rubric evidence audit](docs/rubric-evidence-crosswalk.md) · [Student checklist](docs/final-student-checklist.md)

## Dashboard sections

| Section | What to review |
|---|---|
| Executive Command Center | Investment action, governance status, historical valuation, allocation cap, and modeled mandate metrics and assessment-date freshness. |
| Corporate Valuation | Scenario values versus the historical close, enterprise-to-equity bridge, economic price ceiling, and WACC/terminal-growth sensitivity. |
| Portfolio Construction | Optimized weights, risk and return, active mandate, benchmark comparisons, and CSV downloads. |
| Integrated Scenario Analysis | Valuation-to-allocation constraints, documented synthetic tests, the completed historical sensitivity, separately labeled stress diagnostics, and optional signal evidence. |
| AI Committee Review | Run evidence-bound research through Purdue GenAI Studio or the manual fallback. Review automated validation, the Python-derived gate, financial eligibility, and human source verification separately. Download the audit with every attempt. |
| Validation and Governance | Current internal checks, source references, independent validation gaps, and decision-use approval conditions. |

[Provenance](docs/reuse-and-provenance.md) · [Baseline validation](docs/baseline-validation.md) · [Requirements](docs/capstone-requirements.md) · [Architecture](docs/architecture.md)

[Financial integration](docs/financial-integration.md) · [Assumptions](docs/financial-assumptions.md) · [Data dictionary](docs/data-dictionary.md) · [Phase 2 validation](docs/phase-2-validation.md) · [Phase 3 validation](docs/phase-3-validation.md)

[AI reviewer setup and manual fallback](docs/ai-component.md) · [Phase 4 validation](docs/phase-4-validation.md) · [Independent AI challenge template](docs/validation-and-ai-use.md)

The December 8 Purdue live review passed automated validation on its second completion under contract v2. Python derived **Material concerns**, and a recorded chronology challenge blocked advancement. The historical proposal remained financially blocked with zero direct Deere allocation. [Live audit evidence index](evidence/ai_reviews/README.md)

The historical reference-price sensitivity is complete and published. The price moved from $676.08 to $540.86 in the hypothetical case, with eight of eight grouped predictions confirmed. Both cases retained a 0% direct allocation, investment deferral, and REVISE governance. The historical run demonstrated no binding allocation change. [Prediction lock](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Published results commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622)

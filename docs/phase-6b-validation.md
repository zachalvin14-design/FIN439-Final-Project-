# Phase 6B technical validation

**Subsequent status.** This historical phase report records the status at its checkpoint. Zachary Alvin personally verified and signed the chronology correction on December 8, 2026. The archived advancement status remains blocked, and independent financial verification remains open. [Signed worksheet](ai-challenge-review-worksheet.md)

Validated on December 8, 2026 with CPython 3.9.6 and macOS 26.6.2 on arm64. The starting revision was `dc6ae4616ea48546716fbdf4d938e4d8069b3622`.

## Results

| Check | Result |
|---|---|
| Full local suite | 141 passed |
| Public suite | 112 passed using the installed pinned environment and the publication test files |
| Dependency consistency | `pip check` passed |
| Credential-free loopback startup | Streamlit root returned HTTP 200 and `/_stcore/health` returned HTTP 200 with `ok` |
| Six-view functional checks | Streamlit AppTest exercised all views, shared policy changes, historical evidence, and mocked review workflow |
| Browser visual inspection | Outstanding. The in-app browser was unavailable and Safari computer-use permission was unavailable. |
| Financial and evidence preservation | The financial engine, assumptions, policies, AI validation engine, locked prediction, formal runner, published experiment artifacts, and archived AI exports match their approved bytes. |

Run the local suite with the README test command. For the public subset in a checkout with ignored legacy files, append:

```text
tests/test_ai_risk_reviewer.py tests/test_dashboard.py tests/test_integration.py tests/test_public_financial_validation.py corporate/test_model.py
```

The Phase 6A baseline was 119 local cases and 90 tracked cases. The 29 additional local legacy cases cover return and volatility arithmetic, mandate and constraint checks, solver rejection, stress and turnover costs, point-in-time signal availability and provenance, and committee-authority guardrails. These files remain ignored. Phase 6B added 22 independently authored public cases and expanded assertions in the existing mocked review tests. The new fixtures cover malformed or nonfinite valuation inputs, invalid covariance, a closed-form optimizer benchmark, infeasible bounds, absent Deere risk, freshness boundaries, synthetic turnover and vintage selection, and dashboard cap and evidence presentation.

## Before and after

| Area | Phase 6B change |
|---|---|
| Executive and allocation | A positive effective cap remains visible if the portfolio is infeasible. Actual optimized weight reads **Unavailable**. Historical dates, current assessment date, verification and freshness are separate. |
| Corporate valuation | Policy thresholds show observed values and applicable limits alongside source and freshness status. Formulas explain their different denominators. |
| Portfolio and scenarios | The illustrative reference allocation is labeled separately from observed benchmarks. Gross mandate, net stress costs, Treasury duration, allocation feasibility and authorization have distinct labels. |
| Historical experiment | Scenario and governance views link the original prediction lock and published results. They distinguish the zero-allocation historical outcome from the binding synthetic demonstration. |
| AI and governance | Review dates, evidence version, source links, attempt sequence, and dated reviewer entries are visible or exportable. The archived chronology challenge remains unresolved. |

The checks are automated and local. Independent source and model review, student challenge resolution, fresh external install and cold run, browser accessibility review, and committee authorization remain outstanding. The formal experiment was not rerun and no live Purdue requests were made.

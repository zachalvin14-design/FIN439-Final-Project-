# Meridian Integrated Financial Intelligence

**FIN 439 — Integrated Financial Analysis System**

**Committee Decision Memorandum**

| | |
|---|---|
| Prepared for | Investment and Model Governance Committee |
| Prepared by | Zachary Alvin |
| Status | AI-assisted draft pending student review and acceptance |

## 1. AI-use and student-responsibility disclosure

OpenAI ChatGPT and Codex assisted with project development, research, pre-experiment prediction preparation, documentation, validation, and drafting this memorandum. The student reported an instructor exception permitting AI-assisted prediction preparation and personally reviewed and attested to the published prediction. Independent confirmation of the original instructor authorization remains pending. The prediction attestation applies to the locked record. The student’s acceptance of this memorandum remains open.

The financial engine calculates valuations, eligibility, and portfolio weights deterministically. The formal changed-input experiment used that engine with AI review disabled and no prior qualitative clearance. The separate guarded Purdue review produced qualitative findings that require source checking and human oversight. AI-assisted research and automated reproducibility checks provide evidence for review. Independent human source verification, model review, and committee authorization remain outstanding. The final analysis and decisions are the student's responsibility. This project is educational and is not investment advice.

## 2. Executive summary

**Investment decision — DEFER.** Keep direct Deere exposure at zero under the modeled mandate. The September 1, 2026 reference price of **$676.08** exceeds the **$345.51** upside intrinsic value and the **$241.34** historical economic price ceiling. The base margin of safety and modeled downside loss fail policy. Source verification and compatible one-year Deere risk inputs are also outstanding.

**System governance decision — REVISE.** Retain Meridian for supervised educational analysis and validation. The public release reproduced the historical valuation, illustrative portfolio, and recommendations from a fresh environment. The system correctly links corporate eligibility to a hard Deere allocation limit and preserves a separate human decision process. Live decision-use approval requires independent evidence, model and usability review, a documented qualitative challenge disposition, and explicit committee action. [Clean-checkout validation](clean-checkout-validation.md) · [Financial integration](financial-integration.md)

## 3. Corporate financial analysis

| September 1, 2026 historical assessment | Result | Decision relevance |
|---|---:|---|
| Deere reference close | $676.08 | Archived market observation |
| WACC | 9.6705% | Nominal USD discount rate |
| Downside / base / upside intrinsic value | $198.96 / $283.93 / $345.51 | All scenarios below the historical close |
| Base scenario valuation gap | −58.00% | Base intrinsic value relative to the reference price |
| Base margin of safety | −138.11% | Below the 15.00% minimum |
| Modeled downside loss | 70.57% | Above the 30.00% maximum |
| Historical economic price ceiling | $241.34 | Lower of the two economic threshold prices |
| Recorded financial eligibility | Evidence required | Economic thresholds fail and source verification remains open |

The scenario gap equals intrinsic value divided by price minus one. Base margin of safety equals one minus price divided by base intrinsic value. Modeled downside loss equals the greater of zero and one minus downside intrinsic value divided by price. Because the first two ratios use different denominators, the −58.00% gap and −138.11% margin of safety describe different measures. Modeled downside loss describes a valuation scenario. It carries no probability estimate or one-year return forecast. [Published full-precision results](experiments/reference-price-results/results.json)

Meridian values Equipment Operations through a dated discounted free cash flow model, then bridges to parent equity with net debt, intercompany receivables, a separate Financial Services valuation, and other claims. Base terminal value represents **67.33%** of Equipment Operations enterprise value. The model assumes **2.5% terminal growth** and **12% base terminal ROIC**, implying reinvestment of about **20.83%** of terminal NOPAT. Equipment recovery margins, the provisional FY2031 forecast, straight-line stub timing, operating working-capital classification, and the **1.4×** base Financial Services book multiple are material judgments. The **270.7 million** quarterly diluted weighted-average share count is a valuation-date proxy. [Model assumption review](model-assumption-review.md)

The forecast uses **$17.5 million** of amortization for the FY2026 stub and **$70 million** annually. The August 10-Q estimates **$38 million** of consolidated intangible amortization for the remainder of FY2026 and **$157 million** in FY2027. The Equipment Operations scope and the filing’s consolidated scope require reconciliation. Holding total D&A constant, the split alone does not change FCFF. An independent reviewer should test total D&A, cash-flow and statement effects, and any required bridge changes before approval. [Source reconciliation](financial-source-verification.md) · [Deere Form 10-Q, Note 12](https://www.sec.gov/Archives/edgar/data/315189/000110465926102213/de-20260802x10q.htm)

Phase 6C matched the close and comparable historical filing inputs through AI-assisted source reconciliation. The financial engine’s source-verification flag remains false. The December 8 dashboard check assessed the same archived inputs as **98 days old**, beyond the **seven-calendar-day** policy window. The fixed-date experiment assessed them on September 1. The current assessment therefore adds a freshness failure while retaining the historical valuation and the same deferral. [Source reconciliation](financial-source-verification.md) · [Clean-checkout comparison](clean-checkout-validation.md)

## 4. Investment and portfolio analysis

The one-year mandate minimizes modeled portfolio variance subject to long-only and fully invested weights, an expected **gross annual return of at least 6.50%**, and a **3.00% minimum combined Treasury reserve**. The maximum direct Deere weight is **5.00% when eligible**, subject to the effective bound after financial and risk checks.

| Optimized sleeve | Archived weight |
|---|---:|
| Treasury Bills | 0.00% |
| Treasury 10-Year Note | 22.18% |
| Investment Grade Bonds | 44.50% |
| Global Equity | 33.32% |
| Deere direct | 0.00% |

The modeled portfolio passes with **6.50% gross expected annual return**, **8.67% annual volatility**, and **22.18% Treasury reserve**. The Treasury Bills weight rounds to zero. The notes carry duration and mark-to-market exposure, even though the policy counts them toward the reserve. Liquidity needs call for a separate review of what can be sold, when, and at what cost.

Returns, volatilities, and the factor-derived covariance matrix are illustrative inputs. The 6.50% output is a modeled expectation at the mandate floor, and realized or net outcomes can differ. Compatible one-year Deere expected return, annualized volatility, and covariance inputs are unavailable. The feasible sleeve portfolio demonstrates compliance with the modeled mandate at a zero Deere weight. Authority to deploy capital requires a separate decision. [Financial assumptions](financial-assumptions.md) · [Published weights and results](experiments/reference-price-results/results.json)

## 5. Corporate-to-investment integration

The valuation component supplies price, intrinsic values, the valuation and price dates, and evidence status. The eligibility gate converts the values into margin and downside diagnostics, checks financial and evidentiary policies, and sets a candidate cap. The investment component requires compatible independent Deere risk evidence before a positive cap can be effective. The optimizer consumes the effective cap as a hard upper bound while enforcing return, reserve, full-investment, and long-only constraints. The resulting portfolio status and optimized weight inform the investment action. A favorable guarded review can advance a qualifying positive-weight proposal to human committee consideration. [Integration details](financial-integration.md) · [Tracked integration tests](../tests/test_integration.py)

The historical experiment kept the effective bound at zero. The synthetic tests demonstrate a different result under qualifying inputs. With the same synthetic portfolio inputs and a **9.2%** target, the nonqualifying corporate valuation produces an infeasible portfolio. The qualifying valuation permits a positive Deere bound and a feasible solution with a positive Deere weight. That establishes a binding response in the tested integration pathway. The hypothetical historical price did not cross the financial or evidence gates. [Historical analysis](experiments/reference-price-results/ANALYSIS.md) · [Integration tests](../tests/test_integration.py)

## 6. Locked changed-input experiment

The approved experiment changed only the historical reference price from **$676.08** to **$540.86**, a reduction of approximately **20%** after cent rounding. Financial inputs, WACC, scenario intrinsic values, risk-data availability, policy, constraints, and decision date were held fixed. The prediction was on public GitHub before the deterministic AI-off run on December 8, 2026. All **eight grouped predictions** were confirmed. [Original prediction-lock commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Published results commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622)

| Metric | Archived price | Hypothetical price | Change |
|---|---:|---:|---:|
| Reference price | $676.08 | $540.86 | −$135.22 |
| Downside valuation gap | −70.57% | −63.21% | +7.36 pp |
| Base valuation gap | −58.00% | −47.50% | +10.50 pp |
| Upside valuation gap | −48.90% | −36.12% | +12.78 pp |
| Base margin of safety | −138.11% | −90.49% | +47.62 pp |
| Modeled downside loss | 70.57% | 63.21% | −7.36 pp |
| Effective cap / actual Deere weight | 0.00% / 0.00% | 0.00% / 0.00% | 0 pp |
| Investment / governance | Defer / REVISE | Defer / REVISE | Unchanged |

Percentage-point changes use the unrounded results. The lower price improved every valuation gap, yet remained above the upside intrinsic value and failed both economic policy thresholds. Evidence and risk-data constraints persisted. The optimizer received the same zero bound and returned identical sleeve weights and mandate results. This demonstrates price sensitivity in valuation diagnostics. A binding historical allocation change remains undemonstrated. [Full results and prediction assessment](experiments/reference-price-results/ANALYSIS.md)

## 7. Guarded AI committee review

The reviewer interprets qualitative operating, financing, and market developments using supplied evidence summaries. Local validation checks the structured schema, case identity, required topics, authoritative financial-state echo, allowed evidence IDs, same-topic citations, and matching passages. It rejects out-of-schema or detectable unsupported quantitative claims and invalid citations. The live route allows one initial completion and up to two corrections based on validator diagnostics. Python derives the qualitative status from validated findings. The review cannot alter the DCF, financial gate, allocation cap, or portfolio weights. Advancement requires favorable current review, human source verification, and a qualifying financial proposal. Final authorization remains with the committee. [AI review design](ai-component.md)

The preserved live record includes rejected responses and a corrected contract v2 response that passed automated checks and yielded **Material concerns**. The December chronology challenge remains unresolved and the challenged gate blocks advancement. The August Form 10-Q describes **expected FY2026 weakness relative to FY2025**. The November release projects FY2027 large-agriculture industry growth from the subsequent base. The two statements can coexist if demand partially recovers after a decline. The evidence supports examining the timing and durability of recovery. It does not on its own establish a contradiction or realized recovery. The student must independently check the passages, record a disposition, and consider whether other material concerns remain. November evidence was confined to the later qualitative review. [Live evidence index](../evidence/ai_reviews/README.md) · [Student challenge worksheet](ai-challenge-review-worksheet.md) · [August Form 10-Q](https://www.sec.gov/Archives/edgar/data/315189/000110465926102213/de-20260802x10q.htm) · [November release](https://www.sec.gov/Archives/edgar/data/315189/000110465926131741/de-ex99d1.htm)

## 8. Validation and reproducibility

The development suite passed **141 tests** and the public subset passed **112**, including **22** shareable regression cases added during Phase 6B. Phase 6D used an anonymous public clone on macOS arm64 with CPython 3.9.6 and conducted two successful fresh-environment public test runs, including one cache-free dependency installation. Credential-free startup returned **HTTP 200** at the root and health endpoints. AppTest exercised all six dashboard sections and reproduced the financial values and recommendations. Neither AppTest nor HTTP availability establishes visual, accessibility, or independent human acceptance. [Phase 6B validation](phase-6b-validation.md) · [Clean-checkout commands and observations](clean-checkout-validation.md)

The approved financial code and policies, original lock, published experiment results, and archived AI evidence remain preserved. Independent source and model review, external human cold run, and manual browser acceptance remain open. [Phase 6D validation and review readiness](phase-6d-validation.md)

## 9. Material risks and limitations

| Risk | Consequence for decision use |
|---|---|
| Stale historical snapshot and unverified assumptions | The archived price and forecast are unsuitable as current investment inputs. Independently verify dated sources, financing assumptions and the updated valuation. |
| Terminal value and operating recovery | Terminal PV represents roughly two-thirds of equipment EV. Small changes in discounting or sustainable assumptions can materially change equity value. Verify the path to normalized margins, capital needs, and terminal returns. |
| Amortization and bridge scope | Reconcile the forecast schedule to the disclosure. Confirm the finance multiple and payout, recovery of intercompany balances, surplus cash, leases, pensions, contingent claims, and the diluted share proxy. |
| Illustrative portfolio and missing Deere risk | The one-year sleeve assumptions are educational. Historical DCF gaps do not supply compatible Deere return and covariance estimates. The Treasury reserve contains duration risk. |
| AI source interpretation | Traceable citations can support a narrower claim than the AI infers. The challenge needs independent source review and explicit disposition. |
| Human validation and academic evidence | Independent financial review, external cold run, and manual browser acceptance are incomplete. Reconcile the original assignment and rubric, edition requirements, and instructor exception before representing submission compliance. |

## 10. Reversal triggers and conditions

**Reconsider the investment decision when each gate is satisfied.**

1. Obtain a current independently verified market price and updated, independently reviewed valuation. Align evidence with the decision date and the active freshness rule. Resolve material model and source exceptions.
2. Demonstrate **at least 15% base margin of safety** and **no more than 30% modeled downside loss** under the active policy. At those thresholds, recalculate the economic ceiling as the lower of 85% of updated base intrinsic value and updated downside intrinsic value divided by 70%. Clearing the historical **$241.34** ceiling would only address the historical economic tests. Recalculate the ceiling when the valuation assumptions or policy change.
3. Obtain compatible verified one-year Deere total-return expectations, annualized volatility, and covariances with all sleeves. Demonstrate a valid joint covariance matrix and a feasible optimized portfolio that selects a positive Deere weight within the effective cap, while meeting the gross return, reserve, and exposure constraints.
4. Obtain a current guarded qualitative review, a documented independent human source check and disposition of material challenges, and explicit committee authorization before any trade or live funding.

**Reconsider the governance recommendation separately.** Require signed independent source and model reviews, evidence that data and solver controls fail safely, a recorded external cold run and student browser acceptance, closed or explicitly accepted material exceptions, and a documented human authorization workflow. The committee should review change control, ownership of refreshed inputs, and monitoring for stale evidence or mandate breaches before approving a defined scope of use. Governance readiness and direct Deere eligibility remain separate decisions.

## 11. Proposed committee decision

| Decision | Proposal and rationale |
|---|---|
| Investment | **DEFER.** The historical close exceeds all scenario values and fails both economic thresholds. Missing verified evidence and one-year Deere risk inputs keep the effective cap and modeled direct weight at zero. |
| System governance | **REVISE.** Retain the reproducible prototype for supervised educational use. Independent financial validation, challenge disposition, external usability evidence, and authorization are required before live decision use. |

| Responsible party | Proposed action and required evidence | Review checkpoint |
|---|---|---|
| Student analyst | Check original chronology passages, record a signed disposition, and accept or revise the recommendation and limitations in this draft. Complete manual dashboard acceptance. | Before submitting the final memo or relying on qualitative clearance. |
| Independent financial reviewer | Tie original sources to model inputs, review WACC, terminal and bridge assumptions, reconcile amortization scope, and benchmark the optimizer. | Before approving the model or treating its inputs as verified. |
| Portfolio reviewer | Obtain dated compatible Deere evidence and document reserve duration and liquidity. Verify positive allocation only in a feasible, policy-compliant portfolio. | When a refreshed valuation passes the economic gates. |
| External cold-run reviewer | Run the pinned release independently and document install, tests, navigation and browser observations. | Before a claim of independent reproducibility or usability. |
| Committee | Record disposition, approved scope, conditions, and monitoring responsibility. | After the applicable evidence and human checks are complete. |

## 12. Student review and acceptance

| Field | Student entry |
|---|---|
| Student decision | |
| Student rationale | |
| Material disagreements or revisions | |
| Review date | |
| Student signature | |

## 13. Committee disposition

| Field | Committee entry |
|---|---|
| Committee decision | |
| Conditions | |
| Reviewer identity | |
| Review date | |
| Authorization or signature | |

## 14. References and reproducible evidence

- **Public release:** [Verified Phase 6D starting commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/66f4bb450dd2edef6cae2efe3cd043bb6df35278) and [audited code and data release](https://github.com/zachalvin14-design/FIN439-Final-Project-/tree/e477f89d41d97722855918f07fab418c4267294d). Use the [README](../README.md) for credential-free setup.
- **Primary sources:** [Deere historical prices](https://investor.deere.com/stock/default.aspx), [ChartExchange historical close](https://chartexchange.com/symbol/nyse-de/historical/), [FY2025 release](https://www.sec.gov/Archives/edgar/data/315189/000110465925116130/de-20251126xex99d1.htm), [Q3 FY2026 release](https://www.sec.gov/Archives/edgar/data/315189/000110465926098904/de-20260820xex99d1.htm), [Form 10-Q](https://www.sec.gov/Archives/edgar/data/315189/000110465926102213/de-20260802x10q.htm), and [Federal Reserve H.15](https://fred.stlouisfed.org/data/DGS10).
- **Research and model evidence:** [Source reconciliation](financial-source-verification.md), [Assumption review](model-assumption-review.md), [Financial assumptions](financial-assumptions.md), and [Integration](financial-integration.md).
- **Locked record:** [Prediction lock](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc), [Results commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622), [Raw results](experiments/reference-price-results/results.json), and [Prediction comparison](experiments/reference-price-results/ANALYSIS.md).
- **AI and human review:** [Preserved live evidence](../evidence/ai_reviews/README.md), [Chronology worksheet](ai-challenge-review-worksheet.md), [Independent financial review checklist](independent-financial-review-checklist.md), [Cold-run guide](independent-cold-run-guide.md), and [Student dashboard acceptance](student-dashboard-acceptance.md).
- **Validation and submission status:** [Phase 6B validation](phase-6b-validation.md), [Phase 6C scope](phase-6c-validation.md), [Clean-checkout validation](clean-checkout-validation.md), and [Requirements tracker](capstone-requirements.md).

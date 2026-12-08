# Locked Deere reference-price experiment

**AI-use disclosure.** The student prepared the pre-experiment prediction with disclosed generative AI assistance under the documented instructor exception, then personally reviewed, accepted, and signed it. The formal execution was deterministic with AI review disabled in both cases and no prior qualitative clearance. Generative AI assisted with post-experiment validation and analysis. This record is for education.

The formal run started at `2026-12-08T19:32:22.121464+00:00` UTC. Local and anonymous public GitHub `main` matched the prediction lock at `aa1d8d3a890403522d68c405855706cc14be82dc`. The checkout was clean, the output directory was absent, and the runner passed its existing lock checks before loading the valuation. [Permanent prediction-lock commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc)

The exact command ran once from the repository root with Python 3.9.6.

```sh
.venv/bin/python -I -B scripts/run_reference_price_experiment.py
```

The runner wrote to `artifacts/reference-price-experiment/2026-12-08T193222.121464_0000-aa1d8d3a8904/`. The publication copies preserve the full-precision inputs, outputs and environment in [results.json](results.json) and the runner's formatted side-by-side output in [comparison.md](comparison.md).

## Actual results

Changes are hypothetical minus baseline. Rates are percentages, with changes in percentage points (pp). Dollar amounts are per share.

| Field | Archived baseline | Hypothetical | Change |
|---|---:|---:|---:|
| Reference price | $676.08 | $540.86 | −$135.22 |
| Reference price provenance | Archived historical reference close | Hypothetical sensitivity input | Case label changed |
| Valuation and reference price dates | 2026-09-01 | 2026-09-01 | Unchanged |
| Source verified | False | False | Unchanged |
| Model validated | True | True | Unchanged |
| WACC | 9.6705% | 9.6705% | 0 pp |
| Downside intrinsic value | $198.9641326675958 | $198.9641326675958 | $0 |
| Base intrinsic value | $283.93359327431307 | $283.93359327431307 | $0 |
| Upside intrinsic value | $345.5058703858095 | $345.5058703858095 | $0 |
| Downside scenario valuation gap | −70.570919% | −63.213376% | +7.357542 pp |
| Base scenario valuation gap | −58.002959% | −47.503311% | +10.499648 pp |
| Upside scenario valuation gap | −48.895712% | −36.119168% | +12.776544 pp |
| Margin of safety | −138.112015% | −90.488203% | +47.623812 pp |
| Modeled downside loss | 70.570919% | 63.213376% | −7.357542 pp |
| Policy price ceiling | $241.3435542831661 | $241.3435542831661 | $0 |
| Financial eligibility | Evidence required | Evidence required | Unchanged |
| Financial eligibility reasons | E1–E3 below | E1–E3 below | Unchanged |
| Maximum permitted Deere weight | 0% | 0% | 0 pp |
| Actual optimized Deere weight | 0% | 0% | 0 pp |
| Treasury Bills | 3.1362824799209246 × 10⁻¹⁵% | 3.1362824799209246 × 10⁻¹⁵% | 0 pp |
| Treasury 10-Year Note | 22.184564% | 22.184564% | 0 pp |
| Investment Grade Bonds | 44.496225% | 44.496225% | 0 pp |
| Global Equity | 33.319211% | 33.319211% | 0 pp |
| John Deere (direct) | 0% | 0% | 0 pp |
| Gross modeled expected annual return | 6.500000% | 6.500000% | 0 pp |
| Annual volatility | 8.674795% | 8.674795% | 0 pp |
| Treasury reserve | 22.184564% | 22.184564% | 0 pp |
| Portfolio status | Verified | Verified | Unchanged |
| Solver succeeded | True | True | Unchanged |
| Solver details | Empty | Empty | Unchanged |
| Mandate status | PASS | PASS | Unchanged |
| Mandate failures | None | None | Unchanged |
| Investment action | Defer the investment decision | Defer the investment decision | Unchanged |
| System governance recommendation | REVISE | REVISE | Unchanged |
| Decision reasons | E1–E3 and D1–D2 below | E1–E3 and D1–D2 below | Unchanged |
| Qualitative review status | AI off; no qualitative clearance carried into this run. | AI off; no qualitative clearance carried into this run. | Unchanged |

| ID | Exact reason returned by the engine |
|---|---|
| E1 | Verify price and valuation sources and independently validate material model assumptions. |
| E2 | Base margin of safety is below policy. |
| E3 | Modeled downside loss exceeds policy. |
| D1 | Compatible, verified one-year Deere expected return, volatility and sleeve covariances are required. |
| D2 | System approval requires independent data and model review, guarded AI validation and committee authorization. |

## Prediction versus actual

| Locked prediction | Assessment | Actual |
|---|---|---|
| Lower price improves relative valuation attractiveness across all three scenarios. | Confirmed | Each scenario gap increased. All three remained negative. |
| WACC, the three intrinsic values and the policy price ceiling remain fixed. | Confirmed | All five outputs were identical at JSON precision. |
| Base margin of safety improves and modeled downside exposure decreases. | Confirmed | Margin rose 47.623812 pp and modeled downside loss fell 7.357542 pp. |
| Deere remains financially ineligible for investment under valuation, evidence and risk requirements. | Confirmed | The engine's exact gate status was **Evidence required** in both cases. The two valuation threshold failures persisted and compatible risk inputs were unavailable. |
| Maximum permitted and actual optimized Deere allocations stay at zero. | Confirmed | Both weights were zero in both cases. |
| All five weights, expected return, volatility, reserve and mandate feasibility remain fixed within solver tolerance. | Confirmed | These fields were exactly equal in the raw outputs, including the negligible Treasury Bills solver residual. The mandate passed. |
| Deterministic investment action remains DEFER and governance stays REVISE. | Confirmed | The action text was **Defer the investment decision** and governance was **REVISE** in both cases. |
| Qualitative review status stays unchanged with AI disabled and no carried clearance. | Confirmed | Both cases returned the same AI-off status. |

All eight prediction groups were confirmed. The prediction described operational ineligibility, and the engine reported the more specific **Evidence required** classification because source verification was false. Its valuation threshold failures appeared alongside that evidence status.

## Financial and committee implications

The DCF scenarios use fixed cash flows and discount assumptions. The engine computes each scenario gap as intrinsic value divided by price minus one, base margin of safety as one minus price divided by base intrinsic value, and modeled downside loss as the positive magnitude of the negative downside scenario gap. The lower denominator improves the gaps, while the lower price relative to base intrinsic value raises the margin of safety. At $540.86 the hypothetical price still exceeds the upside intrinsic valuation, and the hypothetical margin of safety and downside loss still fail the 15% minimum and 30% maximum, respectively. The policy price ceiling is the lower of 85% of base intrinsic value and downside intrinsic value divided by 70%. The margin-of-safety limb sets the $241.3435542831661 ceiling under the frozen valuation.

The corporate change propagates into the financial gate through all three gaps, the margin of safety, and downside loss. The gate returns zero capacity because the evidence and valuation conditions fail. The risk check independently keeps the effective bound at zero given the absence of compatible one-year Deere risk inputs. With the same zero bound, sleeve inputs and constraints, the optimizer verifies the same minimum-volatility allocation for both cases. The 6.50% return target is met at equality, and the 22.184564% Treasury reserve exceeds the 3% floor.

The committee action stays **Defer the investment decision** because evidence remains required. **REVISE** remains the governance recommendation because independent data and model review, guarded AI validation, and committee authorization remain outstanding. The run shows that the system records improved valuation diagnostics while enforcing its eligibility and risk gates. Neither case crosses a gate or changes the allocation bound, so this historical sensitivity establishes no binding allocation change or trade response. It uses one price shock, one historical as-of date, fixed educational sleeves and missing Deere risk data.

Reconsideration would require verified, current price and valuation evidence, independent review of material assumptions, and a price or evidence-supported intrinsic valuation that clears both valuation thresholds. It would also require compatible, verified one-year Deere expected return, volatility and sleeve covariances, followed by an optimization that satisfies the portfolio mandate and actually selects a positive weight. Governance advancement also requires the applicable guarded qualitative validation and committee authorization.

## Validation

The JSON parsed with finite values, both publication copies matched the runner artifacts byte for byte, and the captured data reconciled to the price-dependent formulas, portfolio weights, expected return, covariance-derived volatility and Treasury reserve. Comparison of the two case objects showed changes only to price, provenance label and price-dependent diagnostics. The existing automated suite passed all 119 tests.

# FIN 439 locked reference-price sensitivity experiment

## Question and approved input

How do the integrated Deere valuation diagnostics, financial eligibility assessment, and portfolio decision record compare when only the reference share price is replaced?

| Field | Approved setting |
|---|---|
| Single changed field | `Valuation.price`, in USD per Deere common share |
| Baseline | **$676.08**, archived September 1, 2026 closing price |
| Hypothetical case | **$540.86** per share |
| Selection rule | Reduce the archived reference price by 20% and round to cents. The shock size was specified independently of model outputs. |
| Decision date | **September 1, 2026**, fixed for both cases |
| AI | Off for both cases. No live or manual review and no prior qualitative clearance. |

The baseline source is the bundled `market_price` and dated `DE_PRICE` source record. The hypothetical input is a controlled sensitivity at the same reference date. [Bundled price input](../../corporate/inputs.json) · [Price source metadata](../../corporate/sources.json)

## Financial method and controls

Load the historical DCF record once through `load_historical_valuation()`. Use the returned record for the baseline and a dataclass copy with only `price` replaced for the hypothetical case. Both calls to `integration.assess()` use the fixed decision date, the app's four educational sleeve returns and factor-derived covariance, and `Policy()`. Both pass `deere_risk=None`, as the current app does. The runner does not write to the bundled input files.

Keep the FY2026 stub, FY2027–FY2031 forecasts, terminal assumptions, discount rate, all DCF scenario values, source dates, source verification and model-validation flags constant. The historical adapter supplies the verification flags as recorded. The seven-calendar-day financial evidence window, the one-year mandate, long-only constraints, full investment, 6.50% return floor, 3% Treasury reserve floor and conditional 5% Deere policy ceiling remain in place. The existing eligibility logic and SLSQP solver settings apply unchanged. The two cases use identical portfolio risk-data availability. [Financial assumptions](../financial-assumptions.md) · [Financial integration](../financial-integration.md)

## Comparison fields

| Level | Fields |
|---|---|
| Corporate finance | Reference price and provenance, WACC, downside/base/upside intrinsic values and valuation gaps, base margin of safety, modeled downside loss, policy price ceiling, evidence dates and verification flags |
| Investment analysis | Financial eligibility status and reasons, effective maximum permitted Deere weight, actual optimized Deere weight, all five sleeve weights, gross modeled annual return, annual volatility, Treasury reserve, mandate status, solver status and diagnostics |
| Decision analysis | Deterministic investment action, system governance recommendation, decision reasons and qualitative review status |

JSON stores rates and weights as fractions and per-share figures in USD. The comparison report formats rates and weights as percentages. Metrics that depend on a verified set of weights use JSON `null` and display **Unavailable** when no such weights exist. Record both cases without changing the preregistered field set. In the separate post-run analysis, compare actual outcomes with the locked prediction and explain the decision implications and any discrepancy.

## Prior testing and limits

Existing coverage includes the archived close, invalid reference-price inputs, reverse DCF, synthetic valuation changes, and ordinary portfolio policy tests. The inherited Project 2 reserve experiment is separate. The Phase 5A assessment found no evidence in the reviewed tests, saved artifacts or documentation that the approved reference-price pair had been evaluated as an integrated capstone run. [Integration tests](../../tests/test_integration.py) · [Corporate regressions](../../corporate/test_model.py) · [Phase 3 validation](../phase-3-validation.md)

This design measures sensitivity within a historical, educational case. The hypothetical price is not a market observation. Evidence verification, compatible Deere risk data, and committee review remain separate requirements for a current actionable investment recommendation. The run records deterministic recommendations and grants no committee clearance.

## Rubric alignment and reproducibility

The tracker requires a material cross-component handoff, an independently written AI-off prediction published before execution, actual results with decision implications, and a cross-component contradiction or shared-input failure test. It does not state that this specific experiment must produce a binding allocation change, a trade, or any particular numerical result. A more detailed assignment instruction outside the tracker would need to be checked separately.

The design supports validation and sensitivity by changing one input and preserving the recorded safeguards. It supports reproducibility through the public Git lock, fixed date, pinned requirements, and complete output record. It supports financial soundness by separating intrinsic valuations, eligibility, the permitted cap, and any verified allocation. Decision usefulness is addressed by recording both recommendations and requiring the student's comparison and interpretation after execution. [Capstone tracker](../capstone-requirements.md)

The [execution runbook](REFERENCE_PRICE_RUNBOOK.md) specifies the exact command, lock sequence, and publication check. The [student prediction record](LOCKED_PREDICTION.md) starts blank.

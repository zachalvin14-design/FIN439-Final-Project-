# Financial integration

The committee is deciding whether to initiate direct Deere equity exposure in a one-year, long-only, fully invested portfolio. Deere's DCF covers the remaining FY2026 stub, FY2027–FY2031, and a terminal value. It is a long-horizon intrinsic-value model.

For each valuation scenario, the gap is `intrinsic value / price − 1`. Base margin of safety is `1 − price / base intrinsic value`, which uses intrinsic value as the denominator. The modeled downside loss is `max(0, 1 − downside intrinsic value / price)`. For default thresholds the highest price that meets both tests is `min(0.85 × base value, downside value / 0.70)`. These gaps measure relative price and modeled intrinsic value. Annual expected return and statistical loss estimates would require separate evidence.

The optimizer minimizes `wᵀΣw` with nonnegative weights, `sum(w)=1`, `wᵀμ ≥ target`, and the sum of the two Treasury sleeve weights at or above the reserve floor. A Deere cap of zero excludes the direct candidate. An eligible verified candidate can receive any weight from zero to the cap. Portfolio volatility is the square root of variance. The finite, symmetric, positive semidefinite covariance matrix uses annual return units squared. The maximum-return check satisfies the Treasury floor first, then allocates remaining capital by expected return within bounds.

## Phase 2 model recommendations

- **Investment — defer.** The historical valuation fails both economic thresholds and the evidence is out of date for a current decision. Required one-year Deere return and risk inputs are unavailable. The direct Deere cap and proposed allocation are both 0%. Diversified holdings may still carry indirect Deere exposure.
- **System governance — revise.** Advance the prototype for supervised educational use and source review. Approval for decision use requires fresh, traceable financial and risk inputs, independent model and benchmark validation, a tested guarded AI step, and explicit committee approval.

Revisit the direct position after refreshing price, valuation, and risk evidence, passing both valuation thresholds, and confirming a feasible allocation under the active mandate. At the inherited DCF values, the two valuation thresholds imply a historical qualifying price ceiling of approximately $241.34, before evidence and feasibility checks. That figure moves with the assumptions. A verified eligible asset may receive zero if the minimum-risk portfolio has a better alternative. A later breach of data freshness, either valuation threshold, the direct weight cap, or the portfolio mandate would block or reverse the modeled initiation.

## Qualitative progression gate

For a financially eligible, positive optimized position, the displayed action depends on a current guarded qualitative review and the human source check. A material concern, missing evidence, invalid or unavailable review, or unresolved human challenge holds the proposal. An accepted clearance advances it to human committee consideration. The quantitative model and allocation limit remain authoritative. The historical default still defers on financial and evidence grounds. See the [AI reviewer](ai-component.md).

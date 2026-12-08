# Video 2 — Locked experiment and financial validation

**Provisional 3–5 minutes · Rehearsal draft pending student review and official instructions.** Use the published evidence and leave the experiment runner unused.

## 0:00–0:45 · Prediction lock

> **Screen cue.** Open the permanent prediction-lock page. Show the commit and the prediction headings. Open published results in a separate tab.

I used AI to assist with preparing the prediction, analyzing results, and drafting this presentation. I am responsible for reviewing the analysis and the final decisions. This project is for education and is not investment advice.

I wanted to know whether a lower share price would improve Deere’s value case enough to change the portfolio decision. I personally reviewed and signed the prediction before it was locked publicly. The record discloses AI assistance and my report of an instructor exception for prediction preparation. Independent confirmation of the original authorization is still pending.

## 0:45–2:05 · Published comparison

> **Screen cue.** Open the published analysis table. Keep the two price rows and the valuation diagnostics visible. Then open the **Integrated Scenario Analysis** historical sensitivity panel.

The archived September 1 reference price was $676.08. The hypothetical input was $540.86, approximately 20% lower. Only the reference price changed. The assessment date, forecast, WACC, intrinsic values, portfolio assumptions, mandate, and availability of risk data stayed fixed. The formal run was deterministic, with AI review disabled in both cases.

All eight grouped predictions were confirmed. The downside, base, and upside valuation gaps improved by 7.36, 10.50, and 12.78 percentage points, respectively. Those gaps compare each intrinsic value with the reference price. The base margin of safety uses base intrinsic value as its denominator. It improved by 47.62 percentage points but stayed negative. Modeled downside loss fell by 7.36 percentage points and still stood at 63.21%, above the 30% maximum.

The lower price improved the value case, but Deere still failed the thresholds and lacked verified risk inputs. Its effective cap and actual portfolio weight remained zero. The portfolio allocation, investment deferral, and REVISE governance recommendation all stayed the same.

## 2:05–2:50 · Synthetic integration tests

> **Screen cue.** Scroll to **Synthetic cross-component validation**. Show the qualifying and nonqualifying 9.2% cases and the higher-return infeasibility case.

The synthetic tests answer a different question. At a 9.2% modeled return target, a qualifying corporate valuation can open a positive Deere bound and change an infeasible portfolio into a feasible one. A separate contradiction test shows that attractive corporate economics alone cannot rescue an infeasible mandate. Those tests show that the integration responds when the bound matters. The historical experiment demonstrated no binding allocation change.

## 2:50–3:35 · Reproduction record

> **Screen cue.** Open **Validation and Governance**, then show the clean-checkout report with the public test and startup results.

The development suite passed 141 tests, including 112 publicly runnable tests. A separate AI-assisted clean checkout reproduced the app and representative financial outputs, including after a fresh cache-free dependency install. All six dashboard sections rendered in automated checks. Independent human financial review, a classmate cold run, and manual browser acceptance remain outstanding. The published lock and results let a reviewer inspect the experiment without running it again.

[Permanent prediction lock](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/aa1d8d3a890403522d68c405855706cc14be82dc) · [Permanent results commit](https://github.com/zachalvin14-design/FIN439-Final-Project-/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622) · [Published comparison and analysis](../experiments/reference-price-results/ANALYSIS.md) · [Clean-checkout validation](../clean-checkout-validation.md)

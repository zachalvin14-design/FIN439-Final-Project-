# Financial assumptions

## Portfolio policy

| Parameter | Default | Interpretation |
|---|---:|---|
| Decision horizon | 1 year | Expected returns and volatility are annual. |
| Minimum base margin of safety | 15% | Discount to base intrinsic value. |
| Maximum downside loss | 30% | Loss relative to price under the downside valuation scenario. |
| Maximum direct Deere weight | 5% | Upper bound, conditional on valid evidence. |
| Minimum Treasury reserve | 3% | Treasury bills and Treasury notes combined. |
| Minimum expected portfolio return | 6.5% | Gross modeled annual return. Inherited stress diagnostics also show net first-year results after costs. |
| Evidence freshness | 7 calendar days | Maximum age of valuation, price, and Deere risk evidence. Future dates are blocked. |

These are configurable educational policy choices. Portfolio weights are long-only and fully invested, with no leverage or short sales.

## Independently constructed sleeve illustration

| Sleeve | Annual expected return | Annual volatility | Factor loading |
|---|---:|---:|---:|
| Treasury bills | 2.5% | 1.0% | 0.05 |
| Treasury 10-year notes | 4.0% | 6.5% | 0.30 |
| Investment-grade bonds | 5.5% | 8.5% | 0.55 |
| Global equity | 9.5% | 18.0% | 0.70 |

The illustrative construction assigns increasing volatility and expected return from cash to equity. Off-diagonal correlations equal the product of the two loadings and the diagonal equals one. Covariances multiply correlations by both sleeve volatilities. This single-factor construction yields a valid correlation matrix. The reference weights are 10%, 10%, 30%, and 50%. Equal and inverse-volatility reference weights are computed over the four sleeves. These Phase 2 inputs are educational choices without a market observation date, calibration sample, or expected performance claim. Portfolio results differ from the earlier Lab 13 inputs by design. The reference portfolio is a comparison allocation rather than a verified current holding.

No Deere expected return, volatility, or covariance row is assumed. The direct position requires an independently supported annual total-return estimate and compatible annualized risk from synchronized sleeve and Deere observations or a documented factor model. The synthetic fixtures are limited to software validation.

## Historical Deere model

The September 1, 2026 reference close is $676.08. The archive uses public-filing transcriptions and student modeling assumptions. Material limitations include provisional FY2031 assumptions, assumed WACC and terminal reinvestment, a fixed share proxy, and a separate price-to-book estimate for Financial Services. A historical close check does not validate the remaining model evidence. [ChartExchange historical close](https://chartexchange.com/symbol/nyse-de/historical/), [source inventory](../corporate/sources.json), [field-level source map](../corporate/source_map.csv)

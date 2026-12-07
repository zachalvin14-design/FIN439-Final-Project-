# Data dictionary

| Field | Unit and convention | Source or validation |
|---|---|---|
| Valuation date and price date | ISO calendar dates | Deere model inputs and historical close provenance. On or before the decision date and within the active calendar window. |
| Price and downside, base, upside values | USD per Deere share | Historical close and freshly calculated DCF outputs. Positive finite prices and ordered scenarios required. |
| WACC and terminal growth | Annual decimal rates | Deere cost of capital and terminal assumptions. DCF enforces discount rate above terminal growth. |
| Model assumptions and validation status | Description and boolean | Fiscal horizon, reinvestment and Financial Services economics. Internal checks and data-source verification are separate. |
| Return and risk evidence date | ISO calendar date | Verified common point-in-time risk snapshot required for executable Deere sizing. |
| Deere and sleeve expected returns | One-year arithmetic expected total return, decimal | Compatible source and estimation methodology required for decision use. Standalone sleeve values are illustrative. |
| Annual volatility and covariance | Decimal standard deviation and decimal returns squared | Symmetric positive semidefinite matrix. Deere cross-covariance order follows the four sleeve labels. |
| Margin of safety and downside loss | Decimal ratios | Derived using the base value and market price denominators, respectively. |
| Permitted weight and proposed weight | Fraction of portfolio value | Effective bound combines corporate and risk checks. Proposed weight comes from a verified portfolio solve. |
| Reserve and return floors | Decimal fractions | Committee policy. Treasury reserve covers bills and notes. |
| Recommendation | Text | Investment action and governance are separate outputs. |

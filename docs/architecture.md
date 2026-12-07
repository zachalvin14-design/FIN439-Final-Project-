# Phase 2 architecture

1. `corporate/historical.py` loads the bundled dated inputs. It checks source publication dates and calls Deere's original input validation, forecast, reconciliation, WACC, DCF, and equity bridge for all three scenarios. No saved outputs enter the calculation.
2. `integration.py` evaluates price, scenario order, dates, validation status, margin of safety, downside loss and compatible investment risk. It returns the maximum direct Deere weight and reasons. The stock is the final portfolio candidate. Missing risk uses inert numerical placeholders bounded to zero. The display marks those data as unavailable.
3. `analytics.optimize()` minimizes variance with a bounded Deere weight and rechecks the active mandate. The maximum-return feasibility check uses the same cap before calling SLSQP. `stress.py` and `part_two.py` pass that cap through scenario optimization. `committee.py` still serves the inherited portfolio stress diagnostics.
4. `app.py` displays the integrated investment recommendation and the separate system governance recommendation above the inherited portfolio analysis. The optional point-in-time upload stays a diagnostic. `tests/test_integration.py` covers synthetic eligibility, shared-input failures, and the historical numerical baseline.

The app's decision date is the system date. The bundled valuation represents September 1, 2026. The portfolio decision covers one year and uses annual educational sleeve assumptions. Phase 2 implements no external model or market data calls in the application.

# Phase 2 validation

Validation took place December 7, 2026 on macOS arm64, Python 3.9.6, using the Phase 1 project environment and its pinned packages. Phase 1 evidence remains in [baseline validation](baseline-validation.md).

| Check | Exit | Observed result |
|---|---:|---|
| `.venv/bin/python -m pytest -q` | 0 | 61 passed locally, including the ignored inherited portfolio and signal fixtures. |
| `.venv/bin/python -m pytest -q tests/test_integration.py tests/test_dashboard.py` | 0 | 25 passed, including three integrated Streamlit AppTests. |
| `.venv/bin/python -m unittest -q corporate.test_model` | 0 | Seven Deere regression cases passed. |
| `../../.venv/bin/python -m pytest -q tests` in the isolated `artifacts/phase1-regression` directory | 0 | 32 original Meridian regressions passed against the original app and Phase 2 shared optimizer and stress modules. |
| `../../.venv/bin/python -m unittest -q corporate.test_model` in the same directory | 0 | Seven original Deere regression cases passed. |
| `.venv/bin/python -m pip check` | 0 | No broken requirements. |
| `.venv/bin/python -m corporate.deere_project --out artifacts/deere-phase2` | 0 | Fresh WACC 9.6705% and scenario valuations $198.964133, $283.933593, and $345.505870. |
| `.venv/bin/python -m streamlit run app.py --server.headless true --server.address 127.0.0.1 --server.port 8507 --browser.gatherUsageStats false` | 0 on shutdown | Local health endpoint returned 200 and `ok`. Root returned 200 and Streamlit HTML. AppTest separately executed the interactive dashboard without exceptions. |

An initial integration run rejected the voluntary-zero synthetic fixture because its covariance matrix was not positive semidefinite. I adjusted the synthetic cross-covariances to make that particular fixture valid. A separate test retains an invalid covariance matrix and verifies that it blocks Deere. The solver and financial inputs were unchanged by the fixture correction.

In the cross-component test, a synthetic 9.2% return target with a 3% Treasury reserve is infeasible when the corporate gate imposes a zero direct cap. Holding portfolio data and policy constant, a qualifying valuation makes the same target feasible under a 5% Deere cap. A separate 11% target remains infeasible despite attractive synthetic valuation. These are regression cases. No formal Locked Changed-Input experiment was run.

At default settings the dashboard showed 6.50% illustrative expected return, 8.67% annual volatility, 22.18% Treasury reserve, and 0% direct Deere. All active mandate checks passed. The historical margin of safety was −138.11% and the modeled downside loss was 70.57%. The tool outputs were **Defer the investment decision** and **REVISE** for system governance.

## Standalone reproduction

A temporary directory under `artifacts/` received exactly the 32 tracked and proposed files listed by `git ls-files -z -c -o --exclude-standard`, with duplicates removed. It contained no Git metadata, ignored fixtures, or historical source-project reference folders. Using the existing capstone interpreter from that directory, `python -m pytest -q` exited 0 with **32 passed in 1.59 seconds**, and `python -m corporate.deere_project --out artifacts/deere` exited 0. The export used the pinned installed environment. A fresh dependency install and an independent partner cold run were outside this check.

Default portfolio weights were 0.00% Treasury bills, 22.18% Treasury notes, 44.50% investment-grade bonds, 33.32% global equity, and 0.00% direct Deere. Scenario gaps relative to the corroborated September 1 close were −70.57%, −58.00%, and −48.90% for downside, base, and upside respectively.

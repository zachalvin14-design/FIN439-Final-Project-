# Phase 3 validation

December 7, 2026 · macOS arm64 · Python 3.9.6 · Streamlit 1.50.0 · Plotly 7.1.0

## Scope

The six-view dashboard shares the Phase 2 policy controls and financial assessment. Phase 3 adds institutional styling, executive KPI cards, scenario bars with a historical price reference, a corporate bridge and sensitivity heatmap, styled portfolio charts, and a governance view. No changes were made to the Deere calculation engine, source input files, portfolio optimizer, integration gate, committee rules, or stress calculations. The corporate view calls the same valuation engine for the bridge and the established WACC/terminal-growth sensitivity grid.

## Executed checks

| Command or check | Exit | Result |
|---|---:|---|
| `.venv/bin/python -m pytest -q` | 0 | 68 tests passed locally. The suite includes 10 dashboard AppTests and the local legacy Meridian fixtures. |
| `.venv/bin/python -m unittest -q corporate.test_model` | 0 | Seven original Deere regression cases passed. |
| `.venv/bin/python -m pip check` | 0 | No broken requirements found. |
| `.venv/bin/python -m streamlit run app.py --server.headless true --server.address 127.0.0.1 --server.port 8507` | Running at verification | App root returned HTTP 200 and Streamlit HTML. Health endpoint returned HTTP 200 and `ok`. |
| Programmatic dashboard AppTest navigation | 0 | All six views rendered without exceptions. Tests verified scenario values and charts, decisions, portfolio weights and mandate, and the pending AI interface. |

Raising the reserve floor to 25% changed the optimized reserve displayed on both Executive and Portfolio views from 22.18% to 25.00%. Ordinary policy testing also checked that raising the minimum margin of safety from 15% to 25% updated the displayed economic price ceiling from $241.34 to $212.95. An 8% modeled target with a 30% reserve was infeasible, so the dashboard showed unavailable portfolio outputs and a zero proposed Deere position. With missing corporate inputs, it deferred the decision and left valuation outputs unavailable. These tests are ordinary software validation. The formal Locked Changed-Input Record remains untouched.

A smoke check revealed that the Streamlit 1.50 Plotly API treats the newer `width` keyword as a deprecated extra argument. Charts now use the supported default container sizing and explicitly apply the Meridian theme. The inherited diagnostic copy was also corrected to describe the active illustrative benchmark and to identify the uploaded signal as a diagnostic that leaves returns unchanged.

## Phase 2 and Phase 3 financial consistency

| Metric | Phase 2 | Phase 3 |
|---|---:|---:|
| Historical Deere close, September 1, 2026 | $676.08 | $676.08 |
| WACC | 9.6705% | 9.6705% |
| Downside, USD/share | $198.964133 | $198.964133 |
| Base, USD/share | $283.933593 | $283.933593 |
| Upside, USD/share | $345.505870 | $345.505870 |
| Base valuation gap | −58.00% | −58.00% |
| Base margin of safety | −138.11% | −138.11% |
| Modeled downside loss | 70.57% | 70.57% |
| Permitted and proposed direct Deere | 0.00% | 0.00% |
| Modeled portfolio return | 6.50% | 6.50% |
| Annual volatility | 8.67% | 8.67% |
| Treasury reserve | 22.18% | 22.18% |
| Gross modeled mandate | PASS | PASS |

The optimized weights remain 0.00% Treasury bills, 22.18% Treasury notes, 44.50% investment-grade bonds, 33.32% global equity, and 0.00% direct Deere. The tool continues to defer a direct Deere investment and returns REVISE for system governance.

## Standalone export and remaining checks

A temporary export of the 36 publication files included the Streamlit theme and omitted the virtual environment, local course fixtures, historical source-project records, caches, and generated artifacts. Using the existing pinned environment from the temporary directory, `python -m pytest -q` passed **39 tests** and the Deere CLI exited 0 with the same values. This was a standalone source-file check using the installed environment. A fresh install and independent partner cold run remain pending.

Browser automation was unavailable and native Chrome reported that computer-use permissions were not granted. Visual inspection, narrow-screen verification, and screenshots remain pending. AppTest verified rendering and local HTTP verified launch. Corporate evidence is historical and no actionable Deere risk dataset is available. The guarded AI review and formal experiment were completed after this Phase 3 check. [AI review evidence](../evidence/ai_reviews/README.md) · [Experiment analysis](experiments/reference-price-results/ANALYSIS.md)

## Publication review

Reviewed all 36 proposed publication files for credential patterns and excluded paths. No new restricted course materials, private configuration, or generated output was identified. The original Meridian repository was clean at `b1e5b403030c392579014af3559a70e517b27eec`. All nine recorded original Deere hashes matched. The GitHub remote remains `https://github.com/zachalvin14-design/FIN439-Final-Project-.git`.

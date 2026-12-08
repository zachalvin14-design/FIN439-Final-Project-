# Phase 1 baseline validation

These checks were executed in the capstone directory on December 7, 2026. They establish a local software and numerical baseline. Historical Project 1 and 2 validation records are in the reference directory.

## Environment and executed checks

macOS host, Darwin arm64, Apple Command Line Tools Python 3.9.6 (May 22, 2026 build, Clang 21.0.0). The available course-managed Python 3.14 executables were left unused. Python 3.9.6 matches the documented Meridian environment and successfully ran the copied Deere code despite the Deere README's 3.10+ guidance. The exact installed application and test packages are in [requirements-lock.txt](../requirements-lock.txt). The virtual environment's bootstrap tools were pip 21.2.4 and setuptools 58.0.4.

| Executed command | Exit | Observed result |
|---|---:|---|
| `python3 -m venv .venv` | 0 | Isolated capstone environment created. |
| `.venv/bin/python -m pip install -r requirements.txt` | 1, then 0 | Initial sandbox run could not resolve the package index. The authorized retry installed all six direct dependencies and their dependencies. |
| `.venv/bin/python -m pip check` | 0 | No broken requirements found. |
| `.venv/bin/python -m pip freeze > requirements-lock.txt` | 0 | Captured resolved versions for this platform and interpreter. |
| `.venv/bin/python -m pytest -q tests` | 0 | 32 passed in 17.47 seconds, including the inherited dashboard, signal, mandate, and decision checks. |
| `.venv/bin/python -m unittest -v corporate.test_model` | 0 | Seven Deere regression tests passed in 0.008 seconds. |
| `.venv/bin/python -m corporate.deere_project --out artifacts/deere-baseline` | 0 | Source-date and input checks, historical arithmetic, statement articulation, DCF direction and boundary checks, corruption detection, and repeatability passed. |
| `.venv/bin/python -B -c 'import corporate.deere_project'` | 0 | A subprocess probe observed empty stdout and stderr. Corporate file hashes were identical before and after import, and neither default output directory was created. |
| `.venv/bin/python -m streamlit run app.py --server.headless true --server.address 127.0.0.1 --server.port 8507 --browser.gatherUsageStats false` | 1, then 0 | Sandbox denied socket bind. The authorized retry started the server. HTTP probes returned 200 for the root Streamlit HTML and 200 with body `ok` for `/_stcore/health`. SIGINT stopped the server with exit 0. |

Direct versions were Streamlit 1.50.0, NumPy 2.0.2, pandas 2.3.3, Plotly 7.1.0, SciPy 1.13.1, and pytest 8.4.2.

## Executed numerical comparison

Reference values come from the saved Deere v4 output at `../deere_project_v4/output/visible_output.txt` relative to the repository root. The comparison used the unrounded CLI JSON output. Absolute tolerances were half a unit of the last displayed digit, or 0.00005 percentage points for WACC and $0.005 per share for each valuation. The comparison exited 0 after all four assertions passed.

| Metric | Saved reference | Fresh execution | Fresh minus reference |
|---|---:|---:|---:|
| WACC | 9.6705% | 9.670500000000% | 0.000000000000 pp |
| Downside, USD/share | 198.96 | 198.964132667596 | +0.004132667596 |
| Base, USD/share | 283.93 | 283.933593274313 | +0.003593274313 |
| Upside, USD/share | 345.51 | 345.505870385809 | −0.004129614191 |

The raw results are under the ignored `artifacts/deere-baseline/` directory. The execution reproduces the inherited assumptions and metrics. Independent source verification and a partner cold run remain pending. The formal experiment was completed in Phase 5. [Published experiment analysis](experiments/reference-price-results/ANALYSIS.md)

## Local commit recheck

After marking the permission-sensitive copies as ignored, the same portfolio suite passed 32 tests in 2.88 seconds, including three Streamlit AppTests. The Deere suite passed seven tests in 0.008 seconds. The Deere CLI exited 0 and again printed WACC of 9.6705% and downside, base, and upside values of $198.96, $283.93, and $345.51 per share. The recheck used the local source copies described in the README.

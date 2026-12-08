# FIN 439 independent cold-run guide

Review the public Meridian Integrated Financial Intelligence release at commit `e477f89d41d97722855918f07fab418c4267294d`. Use a fresh checkout and record observations before comparing with another reviewer's report. The tested configuration is Apple silicon macOS 26.6.2, CPython 3.9.6, Git, pip, internet access for public dependencies, and a browser. Other platforms remain to be checked. [Public repository](https://github.com/zachalvin14-design/FIN439-Final-Project-) · [Pinned release](https://github.com/zachalvin14-design/FIN439-Final-Project-/tree/e477f89d41d97722855918f07fab418c4267294d)

## Setup and run

```sh
git clone https://github.com/zachalvin14-design/FIN439-Final-Project-.git meridian-cold-run
cd meridian-cold-run
git checkout --detach e477f89d41d97722855918f07fab418c4267294d
git rev-parse HEAD
python3.9 --version
python3.9 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m pip check
env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 .venv/bin/python -m pytest -q -p no:cacheprovider
env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
```

If `python3.9` is unavailable, check whether `/usr/bin/python3 --version` reports 3.9.6. It did on the tested Mac with Apple Command Line Tools. Substitute that executable for the two Python setup commands only if the version matches. Record the substitution. A public cold run expects 112 tests and no credential setup. Leave both AI submission controls unused. Review the locked experiment through its published artifacts and leave the runner untouched.

Open the loopback URL printed by Streamlit, usually `http://127.0.0.1:8501`. Use the sidebar to visit each section.

| Section | Check |
|---|---|
| Executive Command Center | Locate assessment date, valuation date, freshness, source status, eligibility, cap, weight, and both recommendations. |
| Corporate Valuation | Compare all three intrinsic values, WACC, policy thresholds, bridge, and sensitivity chart. |
| Portfolio Construction | Check expected gross return, volatility, reserve, and weights. Find the explanation of Treasury note duration. |
| Integrated Scenario Analysis | Check the completed historical evidence links and distinguish the synthetic and stress sections. |
| AI Committee Review | Verify the provider control is unavailable and inspect the archived chronology without submitting a review. |
| Validation and Governance | Open the evidence links and check that human review remains pending. |

## Blank reviewer feedback form

| Field | Reviewer response |
|---|---|
| Reviewer name | |
| Review date | |
| Revision, operating system and architecture | |
| Python version and interpreter path | |
| Installation success or failure, command, and elapsed time | |
| Automated test results, failures, warnings, and elapsed time | |
| Application startup result, URL, and elapsed time | |
| Dashboard navigation results for all six sections | |
| Desktop usability, keyboard navigation and readability | |
| Narrow-screen usability, width or device used | |
| Problems and first failing command or view | |
| Suggested improvements | |
| Reviewer signature or confirmation | |

Record the observed value separately from the reference below. Describe any discrepancy with the view name, policy settings, exact output or error, and steps to reproduce. Share screenshots when helpful, omitting personal or credential information. The current assessment date and freshness warnings can differ from the experiment's September 1, 2026 assessment.

| Financial output | Expected | Observed or discrepancy |
|---|---|---|
| Historical reference price | $676.08 | |
| WACC | 9.6705% | |
| Downside / base / upside | $198.96 / $283.93 / $345.51 | |
| Gross annual expected return | 6.50% | |
| Annual volatility | About 8.67% | |
| Treasury reserve | About 22.18% | |
| Actual direct Deere weight | 0.00% | |
| Investment action | Defer the investment decision | |
| System governance | REVISE | |

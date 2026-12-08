# Clean-checkout reproducibility validation

**December 8, 2026.** Codex performed this AI-assisted reproducibility check. Independent human cold-run, desktop, narrow-screen and accessibility review remain open.

The temporary clone was created outside the development project, under the course workspace. It used anonymous public GitHub access. The fresh checkout and public `main` matched `e477f89d41d97722855918f07fab418c4267294d`. The initial worktree was clean. No installed environment, private tests, credential settings or ignored course materials were copied. [Public release](https://github.com/zachalvin14-design/FIN439-Final-Project-/tree/e477f89d41d97722855918f07fab418c4267294d)

## Environment and execution

macOS 26.6.2 (25G83), arm64, Apple Command Line Tools CPython 3.9.6, bundled pip 21.2.4. The README's executable name `python3.9` was absent from PATH. `/usr/bin/python3 --version` returned the exact required version, so that executable was used for environment creation. The original version pins were installed without modifications.

| Step | Observation | Elapsed |
|---|---|---:|
| Anonymous clone | Exact SHA verified and initial worktree clean | 0.462 s |
| Create fresh `.venv` | Succeeded with CPython 3.9.6 | 1.726 s |
| Initial install | Sandbox DNS retries for PyPI, followed by no available distribution for `altair==5.5.0` | 7.979 s |
| Network-enabled install | All pins installed. pip used cached public wheels. | 16.018 s |
| Second fresh environment | Created `.venv-uncached` to isolate a cache-free installation | 1.684 s |
| Network-enabled cache-free install | All pins downloaded from the public index and installed | 21.132 s |
| Dependency consistency | Both environments reported no broken requirements | 0.635 / 0.575 s |
| Public suite | 112 passed in both environments, 0 failures, 0 warnings reported by pytest | 22.87 / 22.64 s |
| Loopback server | Health HTTP 200 and `ok`, root HTTP 200. Server stopped after probing. | 1.022 s to successful health probe including one retry |
| Direct six-section AppTest | All six rendered without exceptions. AI provider control was disabled. | 1.572 s |

Elapsed times are shell wall times unless reported by the test runner. Sandbox DNS failure was resolved by approved network access. Sandbox Python reported a Darwin temporary directory warning and fell back to `/tmp`. Both successful installations emitted a pip upgrade notice and retained the bundled pip. The first health probe was refused before the listener was ready. Streamlit printed an optional Watchdog performance suggestion, and bare-mode AppTest emitted a missing `ScriptRunContext` notice. Neither required an installation change. No additional package or local fixture was needed. The second environment was untracked scratch data outside the development repository.

## Commands

The anonymous ref request ran outside the clone. The clone command ran from the empty scratch directory.

```sh
env -i PATH=/usr/bin:/bin GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0 LC_ALL=C git -c credential.helper= -c core.askPass=/usr/bin/false -c http.followRedirects=false ls-remote --exit-code https://github.com/zachalvin14-design/FIN439-Final-Project-.git refs/heads/main
time env -i PATH=/usr/bin:/bin GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0 LC_ALL=C git -c credential.helper= -c core.askPass=/usr/bin/false clone --branch main https://github.com/zachalvin14-design/FIN439-Final-Project-.git .
git rev-parse HEAD
git status --short --branch
env -i PATH=/usr/bin:/bin /usr/bin/python3 --version
time env -i PATH=/usr/bin:/bin /usr/bin/python3 -m venv .venv
time env -i PATH=/usr/bin:/bin PIP_CONFIG_FILE=/dev/null .venv/bin/python -m pip install -r requirements-lock.txt
time env -i PATH=/usr/bin:/bin /usr/bin/python3 -m venv .venv-uncached
time env -i PATH=/usr/bin:/bin PIP_CONFIG_FILE=/dev/null .venv-uncached/bin/python -m pip install --no-cache-dir -r requirements-lock.txt
time env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pip check
time env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 .venv-uncached/bin/python -m pip check
time env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 .venv/bin/python -m pytest -q -p no:cacheprovider
time env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 .venv-uncached/bin/python -m pytest -q -p no:cacheprovider
env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m streamlit run app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
time env -i PATH=/usr/bin:/bin curl -q --retry 15 --retry-connrefused --retry-delay 1 -fsS -w '\nHealth HTTP %{http_code}\n' http://127.0.0.1:8501/_stcore/health
env -i PATH=/usr/bin:/bin curl -q -fsS -o /dev/null -w 'Root HTTP %{http_code}\n' http://127.0.0.1:8501/
```

The direct AppTest used `env -i PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 .venv-uncached/bin/python -B -` with inline Python. It ran `AppTest.from_file("app.py").run()`, selected every sidebar section, asserted the matching section header and no exceptions, inspected the executive and corporate metrics, and asserted the Purdue button was disabled. It read the preserved results JSON for the archived date and AI flag. The experiment runner was never invoked.

## Financial comparison

| Field | Archived fixed-date baseline | Clean checkout on December 8 |
|---|---:|---:|
| Historical reference price | $676.08 | $676.08 |
| WACC | 9.6705% | 9.6705% |
| Downside intrinsic value | $198.9641326675958 | $198.9641326675958 |
| Base intrinsic value | $283.93359327431307 | $283.93359327431307 |
| Upside intrinsic value | $345.5058703858095 | $345.5058703858095 |
| Gross expected annual return | 6.50% | 6.50% |
| Annual portfolio volatility | 8.67% rounded | 8.67% |
| Treasury reserve | 22.18% rounded | 22.18% |
| Actual direct Deere weight | 0.00% | 0.00% |
| Investment action | Defer the investment decision | Defer the investment decision |
| Governance | REVISE | REVISE |

The historical valuation date remains September 1, 2026. The archived experiment assessed both cases on that date. The current dashboard assessed the same archived evidence on December 8, showed **Unverified** sources, and reported **98 days old against a seven-day maximum**. The additional freshness failure did not change the representative results. [Published raw results](experiments/reference-price-results/results.json)

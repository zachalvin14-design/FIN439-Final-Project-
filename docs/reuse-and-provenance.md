# Reuse and provenance

Both source directories are under `/Users/zacharyalvin/Documents/Courses/AIFinance2026/ZacharyAlvin`.

- `Meridian_Portfolio_Analytics/` was on `main` at `b1e5b403030c392579014af3559a70e517b27eec`, with clean porcelain status `## main...origin/main` before copying. The configured origin is [Meridian Portfolio Analytics](https://github.com/zachalvin14-design/Meridian-Portfolio-Analytics).
- `deere_project_v4/` has no verified Git repository. The SHA-256 inventory below fingerprints the original source and inputs captured before copying.

## Inherited code and inputs

The Meridian Python modules, three tests, and six direct dependency pins are unchanged. Reused functions include `analytics.optimize()`, `portfolio_return()`, `portfolio_volatility()`, `mandate_failures()`, `stress.run_scenarios()`, `committee.recommend()`, and `signal_data.evaluate_signal()`.

The Deere package copies `deere_project.py`, `inputs.json`, `peers.json`, `sources.json`, and `source_map.csv` byte-for-byte. Reused functions include `forecast()`, `wacc()`, `dcf()`, `valuation()`, `peer_values()`, `reverse_dcf()`, and `validate_inputs()`. The only inherited Python change is the copy of `test_model.py`, which now uses a package-relative import. The engine resolves input, source, and peer JSON relative to its own file, so the copy keeps those files adjacent. Its CLI output path resolves from the process working directory and this project's run command supplies an ignored output path. The existing main guard prevents the CLI from running on import. The original cold-run helper and prior output directory were left out. Historical documents and a compact saved valuation reference are under `docs/reference/`.

Deere's valuation date is September 1, 2026. The model uses USD millions except per-share values and rates. It discounts remaining fiscal 2026 stub cash flows and fiscal 2027–2031 cash flows using dated year fractions. WACC, terminal growth, and terminal ROIC are assumptions. FY2031 is a provisional extension. The bridge uses estimated cash, a share-count proxy, and separate Financial Services equity. The source map contains inherited figures and filing references that still require independent checks.

Meridian uses illustrative FIN 439 Lab 13 asset-class assumptions with annual return, volatility, and risk-free rate entered as decimal fractions. The original mandate uses a 6.5% modeled annual return floor and a 3% Treasury reserve floor. The baseline stress view considers first-year trading costs. The source project has no dated Lab 13 source artifact or documented distribution license. The signal is optional and the project ships no verified point-in-time observations. No ETF price data was copied.

## Original Deere SHA-256

```text
64787d968c40be3d7edeef141b2ea512674ee5ea7e3cce6526b7792e22840101  deere_project_v4/deere_project.py
29df8acf4f6ae7a31c5d4e6514cb5a1b69c64870e830ec9a20372ede50baa070  deere_project_v4/inputs.json
a49f6a4676bdf8514214ef83ccb916079d3e5f73d545d31d8e92e4e2dd9ab0b2  deere_project_v4/peers.json
46667f0719b28e9bad87c4ef933b8707ac491ffad2f81a0a82c40e8c177a3cad  deere_project_v4/sources.json
e985d5b8e1e814ad46c491d71a7f6586d7f5eb28359f15cda8ebd778c64e574c  deere_project_v4/source_map.csv
204c36fea9ba139afd7c02cfb4bf9c3f2597f148b26f92673f614fbf2e8f582e  deere_project_v4/test_model.py
a23bc501e3ffe685456fa7c1050a00c7c2468320bb0df6f54a0a73bb880f04c9  deere_project_v4/assumption_challenges.csv
a8b8b112aea06ab676230d7a9e7df05507f7100eb398891133159fd5b8316d54  deere_project_v4/peer_policy.md
ac985d560900168e62e3f153c73b9e60ff9fea0027abee9bffe1438c6ca3cc60  deere_project_v4/output/visible_output.txt
```

## Local review

The proposed files contain student attribution, course assumptions, model inputs, and source references. No credential files, environment files, copied Git data, or uploaded market data are included. Neither source provides a repository license. Confirm redistribution rights for reused source and course data before any public push. Keep the historical decision and test records labeled as prior-project evidence.

## Baseline commit and publication review

The initial commit excludes the local copies of `app.py`, `tests/test_portfolio.py`, and `tests/test_signal_and_decision.py` because they embed Lab 13 data. It also excludes `corporate/deere_project.py` because it contains a transcribed training example, the adjacent Deere inputs and source maps as a precaution pending provenance review, and all historical reference documents under the two source-project folders. These local files are ignored in Git. The README records how to restore the exact runtime and test files from authorized source copies. This preserves the financial methodology and the local baseline while limiting the committed material. Publication requires a decision on whether to authorize those files or publish an independently reproducible version with cleared inputs.

## Phase 2 standalone files

The original folders and historical records were preserved. The Phase 2 app extends Meridian's existing comparison, exports, signal review, and stress UI. It replaces the Lab 13 expected returns, volatilities, correlation matrix, and benchmark weights with newly constructed educational inputs documented in [financial assumptions](financial-assumptions.md). The optional signal remains available to inspect and is disconnected from portfolio returns until compatible evidence exists. The historical copies of Lab 13 tests and the baseline regression snapshot remain ignored.

The Deere engine retains the DCF, forecast, accounting checks, financial bridge, scenarios, and listed inputs. The transcribed teaching DCF example was removed from the publishable copy of its internal checks while retaining the independent synthetic perpetuity check and all seven model regression cases. The bundled Deere and peer input files are student model assumptions, point factual observations, financial-statement transcriptions, and source references. No source filing, course handout, raw vendor time series, or third-party reference document is bundled. Only the single supplied Deere close is used by the integrated app. It was corroborated against the public quotation history during Phase 2. Source links and transcriptions still require model-input validation before decision use.

No ignored file is required to run or test the standalone application using the README commands. The original regression fixtures and historical submission records remain local. Publication review still applies to any privately held source material or course reference someone chooses to add later. A student should verify ownership and applicable course sharing rules before committing any new material.

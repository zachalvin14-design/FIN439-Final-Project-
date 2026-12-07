# Phase 4 validation

December 7, 2026 · macOS arm64 · Python 3.9.6 · existing pinned environment

Purdue documentation confirms the fixed chat completions and model-discovery endpoints, bearer authentication, and backend-specific schema options. No `GENAI_API_KEY` was available in the application environment. No live provider call or genuine AI response is claimed. The bundled evidence pack contained five accepted records at validation time. The samples in the tests are synthetic and HTTP transport is mocked.

| Executed check | Exit | Result |
|---|---:|---|
| `.venv/bin/python -m pytest -q` | 0 | 100 passed, including the prior financial and dashboard tests, guarded reviewer cases, mocked HTTP cases, and manual AppTest workflow. |
| `.venv/bin/python -m pip check` | 0 | No broken requirements found. |
| `.venv/bin/python -m streamlit run app.py --server.headless true --server.address 127.0.0.1 --server.port 8508` | Running at verification | Root HTTP 200 with Streamlit HTML. Health HTTP 200 with `ok`. |
| `.venv/bin/python -m unittest -q corporate.test_model` | 0 | Seven original corporate regression cases passed. |
| Publication-files-only temporary export, `python -m pytest -q` | 0 | 71 passed across 44 proposed publication files. The export used the existing pinned interpreter without private course fixtures, credentials or Git metadata. |
| Standalone `python -m corporate.deere_project --out artifacts/deere` | 0 | WACC and all three previously validated valuations reproduced. |

## Guardrails exercised

- A valid synthetic review advances a financially eligible proposal only after a human evidence check. An equally valid material-concern review holds the same financial proposal. A favorable review leaves the historical zero allocation intact.
- Malformed or duplicate-field JSON, unknown IDs, unmatched passages, missing topics, fabricated quantitative prose, out-of-schema weights, trade language, and contradictions with authoritative financial status or the response's own findings are rejected.
- Missing, stale, future-dated, or instruction-like source records block the provider request. Changes to financial policy and source evidence invalidate prior review clearance.
- Mocked Purdue requests verify account model discovery, the documented completion endpoint and schema format, safe authentication and timeout handling, and model-unavailable status. A reflected test credential was withheld.
- AppTest exercises paste, validation, human source attestation, the historical financial block, and invalidation across views. No test response is a record of an actual provider call.

The unchanged historical baseline is $676.08 close, 9.6705% WACC, $198.964133 downside, $283.933593 base, and $345.505870 upside per share. The illustrative portfolio retains 6.50% expected annual return, 8.67% annual volatility, 22.18% Treasury reserve, and 0% permitted and proposed direct Deere. The investment action remains defer and system governance remains REVISE.

The publication scan found no credential-pattern matches or restricted source-project folders in the proposed files. The evidence pack contains project-authored paraphrases of public filings. Original Project 2 remained clean at `b1e5b403030c392579014af3559a70e517b27eec` and all nine recorded Project 1 hashes matched. Source entailment, live API verification, independent validation, and the [student-authored challenge](validation-and-ai-use.md) remain pending. The formal Locked Changed-Input experiment was untouched.

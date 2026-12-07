OpenAI ChatGPT and Codex assisted with project planning, code reuse, software development, debugging, testing, and documentation. Additional AI usage will be disclosed as implemented.

The analysis and final decisions are the student's responsibility. This project is for educational purposes and is not investment advice.

# Meridian Integrated Financial Intelligence

**Zachary Alvin** · FIN 439 · Purdue University, Mitchell E. Daniels School of Business

The capstone will help an investment committee decide whether to initiate, defer, or decline a Deere position and whether and how to size a portfolio allocation under its mandate. Phase 2 connects the Deere valuation model to a direct-position cap in the portfolio optimizer. The dashboard shows a one-year investment assessment and a separate system governance recommendation. Guarded AI and independent decision validation remain pending.

## Run locally

Phase 1 used Python 3.9.6 on macOS arm64. From this repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m pip check
.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1
```

The dashboard uses bundled historical Deere inputs and independently constructed educational portfolio assumptions. It requires no credentials, live data, or copies of previous projects. Open the local URL printed by Streamlit. Review the historical valuation and direct Deere decision, then use the sidebar to change return, reserve, and direct-position policy thresholds. Portfolio comparisons and stress tests appear below the decision. The Deere model runs separately and directs generated reports to the ignored artifacts directory.

```sh
.venv/bin/python -m pytest -q tests/test_dashboard.py tests/test_integration.py
.venv/bin/python -m unittest -v corporate.test_model
.venv/bin/python -m corporate.deere_project --out artifacts/deere-baseline
```

[Provenance](docs/reuse-and-provenance.md) · [Baseline validation](docs/baseline-validation.md) · [Requirements](docs/capstone-requirements.md) · [Architecture](docs/architecture.md)

[Financial integration](docs/financial-integration.md) · [Assumptions](docs/financial-assumptions.md) · [Data dictionary](docs/data-dictionary.md) · [Phase 2 validation](docs/phase-2-validation.md)

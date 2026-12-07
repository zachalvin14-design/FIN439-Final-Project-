OpenAI ChatGPT and Codex assisted with project planning, code reuse, software development, debugging, testing, and documentation. Additional AI usage will be disclosed as implemented.

The analysis and final decisions are the student's responsibility. This project is for educational purposes and is not investment advice.

# Meridian Integrated Financial Intelligence

**Zachary Alvin** · FIN 439 · Purdue University, Mitchell E. Daniels School of Business

The capstone will help an investment committee decide whether to initiate, defer, or decline a Deere position and whether and how to size a portfolio allocation under its mandate. Phase 1 establishes the existing Streamlit dashboard and the independently callable Deere valuation package. The committee decisions, corporate-to-investment bridge, and guarded AI reviewer remain pending.

## Prepare the local baseline

The baseline requires authorized local copies of the source projects alongside this repository. The checkout excludes the files that embed course assumptions or whose redistribution is still under review. From the capstone root, restore the runtime and test fixtures before running the commands below.

```sh
cp ../Meridian_Portfolio_Analytics/app.py app.py
cp ../Meridian_Portfolio_Analytics/tests/test_portfolio.py ../Meridian_Portfolio_Analytics/tests/test_signal_and_decision.py tests/
cp ../deere_project_v4/deere_project.py ../deere_project_v4/inputs.json ../deere_project_v4/peers.json ../deere_project_v4/source_map.csv ../deere_project_v4/sources.json corporate/
```

Use the Meridian source commit and Deere hashes in the [provenance record](docs/reuse-and-provenance.md) to identify the validated versions. Historical references are optional for running the baseline.

## Run locally

Phase 1 used Python 3.9.6 on macOS arm64. From this repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m pip check
.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1
```

The dashboard uses bundled course assumptions and requires no credentials. The Deere model runs separately and directs generated reports to the ignored artifacts directory.

```sh
.venv/bin/python -m pytest -q tests
.venv/bin/python -m unittest -v corporate.test_model
.venv/bin/python -m corporate.deere_project --out artifacts/deere-baseline
```

[Provenance](docs/reuse-and-provenance.md) · [Baseline validation](docs/baseline-validation.md) · [Requirements](docs/capstone-requirements.md) · [Architecture](docs/architecture.md)

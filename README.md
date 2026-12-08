OpenAI ChatGPT and Codex assisted with project planning, code reuse, software development, debugging, testing, and documentation. ChatGPT also assisted in drafting the recorded Phase 4 human challenge. Independent student source verification remains pending.

The analysis and final decisions are the student's responsibility. This project is for educational purposes and is not investment advice.

# Meridian Integrated Financial Intelligence

**Zachary Alvin** · FIN 439 · Purdue University, Mitchell E. Daniels School of Business

Meridian helps an investment committee assess a direct Deere position within a one-year, long-only portfolio. The historical Deere DCF determines an eligibility gate and a maximum direct allocation. The dashboard reports the investment action and system governance recommendation separately. A favorable, source-checked qualitative review is required before a financially eligible direct position can advance to committee consideration.

## Run locally

The documented environment uses Python 3.9.6 on macOS arm64. From this repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m pip check
.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1
```

The dashboard uses bundled historical Deere inputs and independently constructed educational portfolio assumptions. The financial dashboard requires no credentials, live data, or copies of previous projects. The optional Purdue API route requires a personal GenAI Studio key. Open the local URL printed by Streamlit. Use the sidebar to select a section and change policy thresholds. The policy stays active when you switch sections. The Deere model runs separately and directs generated reports to the ignored artifacts directory.

```sh
.venv/bin/python -m pytest -q
.venv/bin/python -m corporate.deere_project --out artifacts/deere-baseline
```

## Dashboard sections

| Section | What to review |
|---|---|
| Executive Command Center | Investment action, governance status, historical valuation, allocation cap, and modeled mandate metrics. |
| Corporate Valuation | Scenario values versus the historical close, enterprise-to-equity bridge, economic price ceiling, and WACC/terminal-growth sensitivity. |
| Portfolio Construction | Optimized weights, risk and return, active mandate, benchmark comparisons, and CSV downloads. |
| Integrated Scenario Analysis | Valuation-to-allocation constraints, documented synthetic tests, active portfolio stress tests, and optional signal evidence. |
| AI Committee Review | Run evidence-bound research through Purdue GenAI Studio or the manual fallback. Review automated validation, the Python-derived gate, financial eligibility, and human source verification separately. Download the audit with every attempt. |
| Validation and Governance | Current internal checks, source references, independent validation gaps, and decision-use approval conditions. |

[Provenance](docs/reuse-and-provenance.md) · [Baseline validation](docs/baseline-validation.md) · [Requirements](docs/capstone-requirements.md) · [Architecture](docs/architecture.md)

[Financial integration](docs/financial-integration.md) · [Assumptions](docs/financial-assumptions.md) · [Data dictionary](docs/data-dictionary.md) · [Phase 2 validation](docs/phase-2-validation.md) · [Phase 3 validation](docs/phase-3-validation.md)

[AI reviewer setup and manual fallback](docs/ai-component.md) · [Phase 4 validation](docs/phase-4-validation.md) · [Independent AI challenge template](docs/validation-and-ai-use.md)

The December 8 Purdue live review passed automated validation on its second completion under contract v2. Python derived **Material concerns**, and a recorded chronology challenge blocked advancement. The historical proposal remained financially blocked with zero direct Deere allocation. [Live audit evidence index](evidence/ai_reviews/README.md)

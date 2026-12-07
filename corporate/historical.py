"""Adapt the bundled Deere research model to the investment gate."""
import json
from datetime import date
from pathlib import Path

from corporate import deere_project
from integration import Valuation


def load_historical_valuation():
    root = Path(__file__).resolve().parent
    inputs = json.loads((root / "inputs.json").read_text())
    sources = json.loads((root / "sources.json").read_text())
    deere_project.validate_inputs(inputs)
    as_of = date.fromisoformat(inputs["valuation_date"])
    for source in sources.values():
        deere_project.require(date.fromisoformat(source["published"]) <= as_of, "Source after valuation date")
    checks = deere_project.tests(inputs)
    results = {}
    for case in ("downside", "base", "upside"):
        rows = deere_project.forecast(inputs, case)
        deere_project.validate(inputs, rows)
        results[case] = deere_project.valuation(inputs, rows, case)
    value = Valuation(
        as_of=as_of,
        price_as_of=date.fromisoformat(sources["DE_PRICE"]["published"]),
        price=inputs["market_price"],
        wacc=results["base"]["wacc"],
        downside=results["downside"]["per_share"],
        base=results["base"]["per_share"],
        upside=results["upside"]["per_share"],
        assumptions=(
            f"Terminal growth {inputs['g']:.1%}",
            f"Base terminal ROIC {inputs['scenarios']['base']['terminal_roic']:.1%}",
            f"Financial Services {inputs['scenarios']['base']['fs_pb']:.2f}× estimated book",
            "FY2026 stub plus FY2027–2031 and terminal value",
        ),
        source_verified=False,
        model_validated=checks["status"] == "PASS",
    )
    return value

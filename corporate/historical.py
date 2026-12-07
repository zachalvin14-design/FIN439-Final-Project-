"""Adapt the bundled Deere research model to the investment gate."""
import hashlib
import json
from datetime import date
from pathlib import Path

from corporate import deere_project
from integration import Valuation


def _historical_inputs():
    root = Path(__file__).resolve().parent
    inputs = json.loads((root / "inputs.json").read_text())
    sources = json.loads((root / "sources.json").read_text())
    deere_project.validate_inputs(inputs)
    as_of = date.fromisoformat(inputs["valuation_date"])
    for source in sources.values():
        deere_project.require(date.fromisoformat(source["published"]) <= as_of, "Source after valuation date")
    return inputs, sources, as_of


def load_historical_valuation():
    inputs, sources, as_of = _historical_inputs()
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


def historical_valuation_details():
    """Report supporting base case and the inherited WACC/g sensitivity grid."""
    inputs, _, _ = _historical_inputs()
    rows = deere_project.forecast(inputs)
    deere_project.validate(inputs, rows)
    base = deere_project.valuation(inputs, rows)
    rates = sorted({0.08, base["wacc"], 0.10})
    growth_rates = (0.02, 0.025, 0.03)
    sensitivity = [
        (rate, growth, deere_project.valuation(inputs, rows, rate=rate, g=growth)["per_share"])
        for rate in rates for growth in growth_rates
    ]
    return base, sensitivity


def historical_input_revision():
    """Fingerprint source metadata and model inputs for review invalidation."""
    root = Path(__file__).resolve().parent
    try:
        return ":".join(hashlib.sha256((root / name).read_bytes()).hexdigest()
                        for name in ("inputs.json", "sources.json", "deere_project.py"))
    except OSError:
        return "historical input files unavailable"

"""Run the preregistered historical reference-price sensitivity after its public lock."""
from dataclasses import asdict, replace
from datetime import date, datetime, timezone
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PREDICTION = "docs/experiments/LOCKED_PREDICTION.md"
GITHUB_URL = "https://github.com/zachalvin14-design/FIN439-Final-Project-.git"
MODEL_BASE_REVISION = "65a84f50e862f82bd8c99e4ec9498073901d94ec"
PREPARATION_FILES = {
    PREDICTION,
    "docs/capstone-requirements.md",
    "docs/experiments/REFERENCE_PRICE_EXPERIMENT.md",
    "docs/experiments/REFERENCE_PRICE_RUNBOOK.md",
    "scripts/run_reference_price_experiment.py",
}
BASELINE_PRICE = 676.08
HYPOTHETICAL_PRICE = 540.86
DECISION_DATE = date(2026, 9, 1)
ASSETS = ("Treasury Bills", "Treasury 10-Year Note", "Investment Grade Bonds", "Global Equity", "John Deere (direct)")
SCENARIOS = ("downside", "base", "upside")
STUDENT_SECTIONS = (
    "Student name", "Authorship timestamp", "Independent prediction", "Financial reasoning",
    "Expected decision implications", "Student authorship declaration", "Student signature",
)


def git(*args, cwd=ROOT, env=None):
    return subprocess.run(
        ["git", "--no-replace-objects", "--no-optional-locks", *args],
        cwd=cwd, env=env, check=True, capture_output=True, text=True, timeout=30,
    ).stdout


def verify_prediction(parent, head):
    template = git("show", f"{parent}:{PREDICTION}")
    prediction = git("show", f"{head}:{PREDICTION}")
    headings = r"(?m)^## (.+)$"
    template_parts = re.split(headings, template)
    parts = re.split(headings, prediction)
    if (tuple(template_parts[1::2]) != STUDENT_SECTIONS or any(p.strip() for p in template_parts[2::2])
            or tuple(parts[1::2]) != STUDENT_SECTIONS or parts[0] != template_parts[0]):
        raise ValueError("Use a prediction-only commit that fills the approved blank template without changing its specification.")
    sections = dict(zip(parts[1::2], (part.strip() for part in parts[2::2])))
    if any(not value for value in sections.values()):
        raise ValueError("Complete all student prediction sections before locking the experiment.")
    timestamp = sections["Authorship timestamp"]
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}[+-][0-9]{2}:[0-9]{2}", timestamp):
        raise ValueError("Use an ISO 8601 authorship timestamp with seconds and a numeric time-zone offset.")
    try:
        authored = datetime.fromisoformat(timestamp)
    except ValueError:
        raise ValueError("Use an ISO 8601 authorship timestamp with a numeric time-zone offset.") from None
    if authored.utcoffset() is None or authored > datetime.now(timezone.utc):
        raise ValueError("The authorship timestamp must include a time-zone offset and cannot be in the future.")


def verify_lock():
    """Require the exact prediction-only revision on the public GitHub main ref."""
    if git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Run from a clean checkout of the published prediction commit.")
    if any(entry[0] != "H" for entry in git("ls-files", "-v").splitlines()):
        raise ValueError("Clear any hidden tracked-file status before running the experiment.")
    head = git("rev-parse", "HEAD").strip()
    parents = git("rev-list", "--parents", "-n", "1", head).split()
    if len(parents) != 2:
        raise ValueError("The prediction lock must be a single-parent commit.")
    parent = parents[1]
    changed = git("diff-tree", "--no-commit-id", "--name-status", "--no-renames", "-r", parent, head).splitlines()
    if changed != [f"M\t{PREDICTION}"]:
        raise ValueError("HEAD must be the prediction-only commit immediately after the approved infrastructure revision.")
    if git("rev-list", "--parents", "-n", "1", parent).split() != [parent, MODEL_BASE_REVISION]:
        raise ValueError("The infrastructure revision must directly follow the approved Phase 4 model revision.")
    preparation = set(git("diff-tree", "--no-commit-id", "--name-only", "-r", MODEL_BASE_REVISION, parent).splitlines())
    if preparation != PREPARATION_FILES:
        raise ValueError("The infrastructure revision must change only the designated preparation files.")
    verify_prediction(parent, head)

    # Query the fixed public repository outside the checkout, without credential helpers or user Git configuration.
    anonymous_env = {
        "PATH": os.defpath,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_TERMINAL_PROMPT": "0",
        "LC_ALL": "C",
    }
    published = git(
        "-c", "credential.helper=", "-c", "core.askPass=/usr/bin/false",
        "-c", "http.followRedirects=false", "ls-remote", "--exit-code", GITHUB_URL, "refs/heads/main",
        cwd=ROOT.anchor, env=anonymous_env,
    ).strip()
    if published != f"{head}\trefs/heads/main":
        raise ValueError("GitHub main must point to the exact local prediction commit.")
    if git("rev-parse", "HEAD").strip() != head or git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("The checkout changed during lock verification.")
    return head, parent


def collect_case(value, price_kind, policy, sleeve_returns, sleeve_covariance):
    from analytics import mandate_failures, portfolio_return, portfolio_volatility, treasury_reserve
    from integration import assess

    assessment = assess(value, policy, DECISION_DATE, sleeve_returns, sleeve_covariance, deere_risk=None)
    gate = assessment.gate
    portfolio = assessment.portfolio
    weights = portfolio.weights if portfolio.status == "Verified" else None
    if weights is not None:
        failures = mandate_failures(weights, assessment.returns, policy.target, policy.reserve)
        mandate = "PASS" if not failures else "FAIL"
    else:
        failures = None
        mandate = "FAIL" if portfolio.status in {"Infeasible", "Constraint violation"} else None
    return {
        "reference_price_type": price_kind,
        "reference_price_usd_per_share": value.price,
        "valuation_date": value.as_of.isoformat(),
        "reference_price_date": value.price_as_of.isoformat(),
        "source_verified": value.source_verified,
        "model_validated": value.model_validated,
        "wacc": value.wacc,
        "intrinsic_value_usd_per_share": {name: getattr(value, name) for name in SCENARIOS},
        "scenario_valuation_gap": dict(zip(SCENARIOS, gate.gaps)) if gate.gaps is not None else None,
        "margin_of_safety": gate.margin,
        "modeled_downside_loss": gate.downside_loss,
        "policy_price_ceiling_usd_per_share": gate.maximum_qualifying_price,
        "financial_eligibility": gate.status,
        "financial_eligibility_reasons": gate.reasons,
        "maximum_permitted_deere_weight": gate.cap,
        "actual_optimized_deere_weight": assessment.proposed_weight if weights is not None else None,
        "portfolio_weights": dict(zip(ASSETS, weights.tolist())) if weights is not None else None,
        "expected_annual_return": portfolio_return(weights, assessment.returns) if weights is not None else None,
        "annual_volatility": portfolio_volatility(weights, assessment.covariance) if weights is not None else None,
        "treasury_reserve": treasury_reserve(weights) if weights is not None else None,
        "portfolio_status": portfolio.status,
        "solver_succeeded": portfolio.solver_succeeded,
        "solver_details": portfolio.details,
        "mandate_status": mandate,
        "mandate_failures": failures,
        "investment_action": assessment.investment_action,
        "system_governance_recommendation": assessment.governance_action,
        "decision_reasons": assessment.reasons,
        "qualitative_review_status": "AI off; no qualitative clearance carried into this run.",
    }


def run_cases(head, infrastructure_revision):
    # Isolated Python does not add the repository to sys.path. Load the checked-out models only after the lock.
    sys.path.insert(0, str(ROOT))
    import numpy as np
    import scipy

    from corporate.historical import historical_input_revision, load_historical_valuation
    from integration import Policy

    started = datetime.now(timezone.utc)
    baseline = load_historical_valuation()
    if (baseline.price, baseline.as_of, baseline.price_as_of) != (BASELINE_PRICE, DECISION_DATE, DECISION_DATE):
        raise ValueError("The archived price or dates do not match the approved specification.")
    changed = replace(baseline, price=HYPOTHETICAL_PRICE)
    policy = Policy()

    # Frozen educational sleeves from app.py, in the same order and with the same factor construction.
    sleeve_returns = np.array([0.025, 0.040, 0.055, 0.095])
    volatility = np.array([0.010, 0.065, 0.085, 0.180])
    loadings = np.array([0.05, 0.30, 0.55, 0.70])
    correlation = np.outer(loadings, loadings) + np.diag(1 - loadings ** 2)
    covariance = np.outer(volatility, volatility) * correlation

    return {
        "experiment": "Meridian historical reference-price sensitivity",
        "started_at_utc": started.isoformat(),
        "code_revision": head,
        "infrastructure_revision": infrastructure_revision,
        "model_base_revision": MODEL_BASE_REVISION,
        "prediction_commit_sha": head,
        "verified_github_ref": "refs/heads/main",
        "decision_date": DECISION_DATE.isoformat(),
        "ai_enabled": False,
        "historical_input_revision": historical_input_revision(),
        "environment": {"python": platform.python_version(), "platform": platform.platform(),
                        "numpy": np.__version__, "scipy": scipy.__version__},
        "policy": asdict(policy),
        "deere_risk_data_available": False,
        "portfolio_sleeve_order": ASSETS[:-1],
        "sleeve_returns": sleeve_returns.tolist(),
        "sleeve_covariance": covariance.tolist(),
        "baseline": collect_case(baseline, "Archived historical reference close", policy, sleeve_returns, covariance),
        "hypothetical": collect_case(changed, "Hypothetical sensitivity input", policy, sleeve_returns, covariance),
    }


PERCENT_FIELDS = {
    "wacc", "scenario_valuation_gap", "margin_of_safety", "modeled_downside_loss",
    "maximum_permitted_deere_weight", "actual_optimized_deere_weight",
    "portfolio_weights", "expected_annual_return", "annual_volatility", "treasury_reserve",
}


def format_value(value, percent):
    if value is None:
        return "Unavailable"
    if isinstance(value, dict):
        return "<br>".join(f"{key}: {format_value(item, percent)}" for key, item in value.items())
    if isinstance(value, (tuple, list)):
        return "<br>".join(format_value(item, percent) for item in value) or "None"
    if percent:
        return f"{value:.4%}"
    if isinstance(value, float):
        return f"{value:.4f}"
    return str(value).replace("|", r"\|").replace("\n", " ")


def comparison_report(results):
    lines = [
        "# Historical Deere reference-price sensitivity", "",
        f"- Execution timestamp (UTC): {results['started_at_utc']}",
        f"- Code revision and published prediction lock: `{results['prediction_commit_sha']}`",
        f"- Approved infrastructure revision: `{results['infrastructure_revision']}`",
        f"- Fixed decision date: {results['decision_date']}",
        "- AI review: Off",
        "- Scope: Historical sensitivity. Committee advancement and current investment approval are outside this run.",
        "",
        "| Field | Archived baseline | Hypothetical case |",
        "|---|---|---|",
    ]
    for field, value in results["baseline"].items():
        percent = field in PERCENT_FIELDS
        lines.append(f"| {field.replace('_', ' ').capitalize()} | {format_value(value, percent)} | "
                     f"{format_value(results['hypothetical'][field], percent)} |")
    return "\n".join(lines) + "\n"


def main():
    if not sys.flags.isolated or not sys.dont_write_bytecode or len(sys.argv) != 1:
        raise SystemExit("Use .venv/bin/python -I -B scripts/run_reference_price_experiment.py with no arguments.")
    try:
        head, parent = verify_lock()
        results = run_cases(head, parent)
        payload = json.dumps(results, indent=2, allow_nan=False) + "\n"
        report = comparison_report(results)
        stamp = results["started_at_utc"].replace(":", "").replace("+", "_")
        out_root = ROOT / "artifacts" / "reference-price-experiment"
        if out_root.resolve() != out_root:
            raise ValueError("The experiment output directory must not be a symlink.")
        directory = out_root / f"{stamp}-{head[:12]}"
        directory.mkdir(parents=True)
        (directory / "results.json").write_text(payload, encoding="utf-8")
        (directory / "comparison.md").write_text(report, encoding="utf-8")
    except (subprocess.SubprocessError, OSError) as error:
        raise SystemExit(f"Experiment stopped during repository verification or file access ({type(error).__name__}).") from None
    except ValueError as error:
        raise SystemExit(f"Experiment stopped: {error}") from None
    print(f"Experiment results written to {directory.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

"""Known answers and failure cases built from synthetic inputs."""
from dataclasses import replace
from datetime import date, timedelta
from math import sqrt

import numpy as np
import pandas as pd
import pytest

from analytics import optimize, portfolio_volatility
from dashboard import freshness_status
from integration import Policy, Valuation, assess, corporate_gate
from signal_data import evaluate_signal
from stress import transaction_cost

AS_OF = date(2026, 2, 10)
POLICY = Policy()
VALUATION = Valuation(AS_OF, AS_OF, 70, 0.08, 65, 100, 120, ("Synthetic",), True, True)


@pytest.mark.parametrize("field,value", [
    ("price", float("nan")), ("wacc", float("inf")), ("base", "100"),
    ("upside", True), ("downside", 115), ("price_as_of", "2026-02-10"),
])
def test_invalid_valuation_closes_gate(field, value):
    gate = corporate_gate(replace(VALUATION, **{field: value}), POLICY, AS_OF)
    assert gate.status == "Evidence required"
    assert gate.cap == 0


@pytest.mark.parametrize("covariance", [
    [[0.01, 0.001], [0.002, 0.04]],
    [[0.01, 0.03], [0.03, 0.04]],
    [[0.01, 0], [0, float("nan")]],
    [[0.01]],
])
def test_invalid_covariance_returns_no_allocation(covariance):
    result = optimize([0.02, 0.12], covariance, 0.06, 0)
    assert result.status == "Invalid inputs"
    assert result.weights is None


def test_two_asset_closed_form_benchmark():
    # For x in the second asset, variance is .01(1-x)^2 + .04x^2.
    # The unconstrained minimum is x=.2. A 6% return floor forces x>=.4.
    covariance = np.diag([0.01, 0.04])
    result = optimize([0.02, 0.12], covariance, 0.06, 0)
    assert result.status == "Verified"
    assert result.weights == pytest.approx([0.60, 0.40], abs=1e-9)
    assert portfolio_volatility(result.weights, covariance) == pytest.approx(sqrt(0.01))


def test_infeasible_target_is_detected_before_solver(monkeypatch):
    def unexpected_solver(*args, **kwargs):
        pytest.fail("An unreachable target must be detected before solving.")

    monkeypatch.setattr("analytics.minimize", unexpected_solver)
    result = optimize([0.01, 0.03, 0.15], np.eye(3), 0.05, 0.4, candidate_cap=0.1)
    assert result.status == "Infeasible"
    assert result.weights is None


def test_missing_risk_keeps_qualifying_candidate_out_of_portfolio():
    assert corporate_gate(VALUATION, POLICY, AS_OF).cap == 0.05
    result = assess(VALUATION, POLICY, AS_OF, [0.03, 0.08], np.diag([0.001, 0.02]))
    assert result.gate.status == "Evidence required"
    assert result.gate.cap == result.portfolio.weights[-1] == 0
    assert result.investment_action == "Defer the investment decision"
    assert result.governance_action == "REVISE"


@pytest.mark.parametrize("days,status", [(-1, "Future-dated"), (7, "Within policy"), (8, "Stale")])
def test_freshness_display_agrees_with_gate_at_policy_boundary(days, status):
    decision_date = AS_OF + timedelta(days=days)
    assert freshness_status(VALUATION, POLICY, decision_date).startswith(status)
    gate = corporate_gate(VALUATION, POLICY, decision_date)
    assert (gate.status == "Eligible") == (days == 7)


def test_turnover_cost_uses_single_side_of_cash_reallocation():
    cost = transaction_cost(np.array([0.65, 0.35]), np.array([0.25, 0.75]), 25)
    assert cost == pytest.approx(0.40 * 0.0025)


def test_signal_excludes_late_vintage_even_when_source_is_attested():
    records = pd.DataFrame([
        ("2026-01-01", "2026-01-02T10:00:00Z", 90),
        ("2026-02-01", "2026-02-02T10:00:00Z", 100),
        ("2026-02-01", "2026-02-12T10:00:00Z", 80),
    ], columns=["observation_date", "available_at", "value"])
    records = records.assign(series="Synthetic", source="Fixture", evidence="Test only")
    records["published_at"] = records["available_at"]
    result = evaluate_signal(records, "2026-02-10T16:00:00Z", confirmed=True)
    assert result.status == "Source attested"
    assert result.excluded == 1
    assert result.change == pytest.approx(100 / 90 - 1)

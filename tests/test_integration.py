"""Synthetic known-answer inputs unless a test names the historical package."""
from dataclasses import replace
from datetime import date, timedelta

import numpy as np
import pytest

from analytics import mandate_failures, treasury_reserve
from corporate.historical import load_historical_valuation
from integration import DeereRisk, Policy, Valuation, assess, corporate_gate
from stress import run_scenarios, scenarios

AS_OF = date(2026, 9, 1)
POLICY = Policy()
VALUE = Valuation(AS_OF, AS_OF, 100.0, 0.10, 80.0, 125.0, 155.0,
                  ("Synthetic assumptions",), True, True)
RISK = DeereRisk(AS_OF, 0.19, 0.18, (0, 0, 0, 0), "Synthetic annual independent covariance fixture", True)
RETURNS = np.array([0.02, 0.035, 0.05, 0.09])
VOL = np.array([0.01, 0.07, 0.10, 0.22])
COVARIANCE = np.diag(VOL ** 2)


def evaluate(value=VALUE, policy=POLICY, risk=RISK):
    return assess(value, policy, AS_OF, RETURNS, COVARIANCE, risk)


def test_known_answer_financial_metrics():
    gate = corporate_gate(VALUE, POLICY, AS_OF)
    assert gate.gaps == pytest.approx((-0.20, 0.25, 0.55))
    assert gate.margin == pytest.approx(0.20)
    assert gate.downside_loss == pytest.approx(0.20)
    assert gate.maximum_qualifying_price == pytest.approx(106.25)


def test_historical_model_reproduction():
    value = load_historical_valuation()
    assert value.wacc == pytest.approx(0.096705, abs=5e-7)
    assert (value.downside, value.base, value.upside) == pytest.approx(
        (198.964133, 283.933593, 345.505870), abs=1e-6, rel=0,
    )
    assert value.price == 676.08
    assert value.source_verified is False
    assert evaluate(value, risk=None).proposed_weight == 0


def test_eligibility_changes_feasible_set_at_same_investment_inputs():
    # With 3% Treasuries, the 9.2% target needs a bounded high-return Deere position.
    policy = replace(POLICY, target=0.092)
    blocked = evaluate(replace(VALUE, base=110), policy)
    permitted = evaluate(VALUE, policy)
    assert blocked.gate.cap == 0
    assert blocked.portfolio.status == "Infeasible"
    assert permitted.portfolio.status == "Verified"
    assert 0 < permitted.proposed_weight <= POLICY.deere_cap + 1e-8
    weights = permitted.portfolio.weights
    assert weights.sum() == pytest.approx(1, abs=1e-8)
    assert treasury_reserve(weights) >= policy.reserve - 1e-8
    assert not mandate_failures(weights, permitted.returns, policy.target, policy.reserve)
    assert permitted.investment_action == "Initiate a direct Deere position"
    assert permitted.governance_action == "REVISE"


def test_failed_economics_blocks_deere_even_in_feasible_portfolio():
    result = evaluate(replace(VALUE, downside=60))
    assert result.gate.status == "Ineligible"
    assert result.portfolio.status == "Verified"
    assert result.proposed_weight == result.gate.cap == 0
    assert result.investment_action == "Do not initiate a direct Deere position"


def test_attractive_deere_cannot_override_mandate():
    result = evaluate(policy=replace(POLICY, target=0.11))
    assert result.gate.status == "Eligible"
    assert result.portfolio.status == "Infeasible"
    assert result.proposed_weight == 0
    assert result.investment_action == "Do not initiate a direct Deere position"
    assert result.governance_action == "REVISE"


@pytest.mark.parametrize("value", [
    None, replace(VALUE, price=0), replace(VALUE, price=float("nan")),
    replace(VALUE, wacc=float("inf")), replace(VALUE, downside=140),
    replace(VALUE, base=None), replace(VALUE, model_validated=False),
    replace(VALUE, price_as_of=AS_OF - timedelta(days=8)),
    replace(VALUE, as_of=AS_OF + timedelta(days=1)),
])
def test_invalid_missing_or_misaligned_corporate_evidence(value):
    result = evaluate(value)
    assert result.gate.cap == result.proposed_weight == 0
    assert result.investment_action == "Defer the investment decision"


@pytest.mark.parametrize("risk", [
    None, replace(RISK, verified=False), replace(RISK, volatility=float("nan")),
    replace(RISK, covariance_with_sleeves=(1, 1, 1, 1)),
    replace(RISK, as_of=AS_OF - timedelta(days=8)),
])
def test_missing_or_incompatible_risk_blocks_allocation(risk):
    result = evaluate(risk=risk)
    assert result.gate.cap == result.proposed_weight == 0
    assert result.portfolio.status == "Verified"
    assert result.investment_action == "Defer the investment decision"


def test_invalid_policy_and_nonfinite_portfolio_input_fail_closed():
    assert evaluate(policy=replace(POLICY, reserve=1.1)).portfolio.status == "Invalid inputs"
    result = assess(VALUE, POLICY, AS_OF, [0.02, 0.03, np.nan, 0.1], COVARIANCE, RISK)
    assert result.portfolio.status == "Invalid inputs"
    assert result.proposed_weight == 0


def test_low_return_high_risk_deere_can_be_eligible_without_positive_weight():
    result = evaluate(risk=replace(RISK, expected_return=-0.10, volatility=0.5,
                                   covariance_with_sleeves=(0, 0, 0.02, 0.06)))
    assert result.gate.status == "Eligible"
    assert result.proposed_weight <= 1e-8


def test_stress_scenarios_respect_direct_cap():
    result = evaluate()
    assets = ["Bills", "Notes", "Bonds", "Equity", "Deere"]
    vol = np.sqrt(np.diag(result.covariance))
    rows = run_scenarios(scenarios(result.returns, vol, np.eye(5), POLICY.target, POLICY.reserve),
                         result.portfolio.weights, result.returns, result.covariance,
                         result.portfolio.weights, assets, 100, candidate_cap=result.gate.cap)
    verified = [row for row in rows if row["Optimization"] == "Verified"]
    assert verified
    assert all(0 <= row["Deere"] <= result.gate.cap + 1e-8 for row in verified)

"""One-year direct Deere allocation gate and portfolio constraint."""
from dataclasses import dataclass
from datetime import date
from math import isfinite
from typing import Optional

import numpy as np

from analytics import WEIGHT_TOLERANCE, Optimization, optimize


@dataclass(frozen=True)
class Policy:
    margin_of_safety: float = 0.15
    downside_limit: float = 0.30
    deere_cap: float = 0.05
    reserve: float = 0.03
    target: float = 0.065
    max_age_days: int = 7


@dataclass(frozen=True)
class Valuation:
    as_of: date
    price_as_of: date
    price: float
    wacc: float
    downside: float
    base: float
    upside: float
    assumptions: tuple
    source_verified: bool
    model_validated: bool


@dataclass(frozen=True)
class DeereRisk:
    as_of: date
    expected_return: float
    volatility: float
    covariance_with_sleeves: tuple
    methodology: str
    verified: bool


@dataclass(frozen=True)
class Gate:
    status: str
    cap: float
    reasons: tuple
    gaps: Optional[tuple] = None
    margin: Optional[float] = None
    downside_loss: Optional[float] = None
    maximum_qualifying_price: Optional[float] = None


@dataclass(frozen=True)
class Assessment:
    gate: Gate
    portfolio: Optimization
    returns: np.ndarray
    covariance: np.ndarray
    investment_action: str
    governance_action: str
    proposed_weight: float
    reasons: tuple


def finite_number(value):
    return isinstance(value, (int, float, np.floating, np.integer)) and not isinstance(value, bool) and isfinite(value)


def valid_policy(policy):
    limits = (policy.margin_of_safety, policy.downside_limit, policy.deere_cap, policy.reserve)
    return (
        all(finite_number(x) and 0 <= x <= 1 for x in limits)
        and finite_number(policy.target) and policy.target >= -1
        and type(policy.max_age_days) is int and policy.max_age_days >= 0
    )


def corporate_gate(value, policy, decision_date):
    if not valid_policy(policy):
        return Gate("Evidence required", 0, ("Invalid committee policy.",))
    if value is None or not all(
        finite_number(x) and x > 0
        for x in (value.price, value.wacc, value.downside, value.base, value.upside)
    ):
        return Gate("Evidence required", 0, ("Missing or invalid valuation, price or WACC.",))
    if not value.downside <= value.base <= value.upside:
        return Gate("Evidence required", 0, ("Intrinsic values are out of scenario order.",))

    gaps = tuple(x / value.price - 1 for x in (value.downside, value.base, value.upside))
    margin = 1 - value.price / value.base
    downside_loss = max(0.0, -gaps[0])
    max_price = value.base * (1 - policy.margin_of_safety)
    if policy.downside_limit < 1:
        max_price = min(max_price, value.downside / (1 - policy.downside_limit))
    metrics = (gaps, margin, downside_loss, max_price)
    if not all(isfinite(x) for x in (*gaps, margin, downside_loss, max_price)):
        return Gate("Evidence required", 0, ("Valuation ratios exceed the supported numeric range.",))

    dates = (value.as_of, value.price_as_of)
    issues = []
    if type(decision_date) is not date or any(
        type(d) is not date or not 0 <= (decision_date - d).days <= policy.max_age_days
        for d in dates
    ):
        issues.append("Valuation and price dates must be on or before the decision date and within the freshness window.")
    if not value.assumptions or value.source_verified is not True or value.model_validated is not True:
        issues.append("Verify price and valuation sources and independently validate material model assumptions.")
    failures = []
    if margin < policy.margin_of_safety - 1e-12:
        failures.append("Base margin of safety is below policy.")
    if downside_loss > policy.downside_limit + 1e-12:
        failures.append("Modeled downside loss exceeds policy.")
    if issues:
        return Gate("Evidence required", 0, tuple(issues + failures), *metrics)
    if failures:
        return Gate("Ineligible", 0, tuple(failures), *metrics)
    return Gate("Eligible", policy.deere_cap, ("Corporate valuation thresholds satisfied.",), *metrics)


def assess(value, policy, decision_date, sleeve_returns, sleeve_covariance, deere_risk=None):
    gate = corporate_gate(value, policy, decision_date)
    sleeve_returns = np.asarray(sleeve_returns, dtype=float)
    sleeve_covariance = np.asarray(sleeve_covariance, dtype=float)
    if sleeve_returns.ndim != 1 or len(sleeve_returns) < 2 or sleeve_covariance.shape != (len(sleeve_returns), len(sleeve_returns)):
        return Assessment(gate, Optimization("Invalid inputs", False), sleeve_returns, sleeve_covariance,
                          "Defer the investment decision", "REVISE", 0, ("Portfolio input dimensions are invalid.",))

    returns = np.append(sleeve_returns, 0.0)
    covariance = np.pad(sleeve_covariance, ((0, 1), (0, 1)))
    reasons = list(gate.reasons)
    cap = gate.cap
    risk_usable = False
    if deere_risk is not None and valid_policy(policy) and type(decision_date) is date:
        risk = deere_risk
        cross = risk.covariance_with_sleeves
        risk_usable = (
            risk.verified is True and bool(risk.methodology)
            and type(risk.as_of) is date
            and 0 <= (decision_date - risk.as_of).days <= policy.max_age_days
            and finite_number(risk.expected_return) and risk.expected_return >= -1
            and finite_number(risk.volatility) and 0 < risk.volatility <= 10
            and isinstance(cross, (tuple, list)) and len(cross) == len(sleeve_returns)
            and all(finite_number(x) for x in cross)
        )
        if risk_usable:
            trial = covariance.copy()
            trial[:-1, -1] = trial[-1, :-1] = cross
            trial[-1, -1] = risk.volatility ** 2
            risk_usable = bool(np.all(np.isfinite(trial)) and np.linalg.eigvalsh(trial).min() >= -1e-12)
            if risk_usable:
                covariance = trial
                returns[-1] = risk.expected_return
    if not risk_usable:
        reasons.append("Compatible, verified one-year Deere expected return, volatility and sleeve covariances are required.")
        cap = 0
    # The placeholder return and covariance are inert under the zero weight bound.
    if cap != gate.cap:
        gate = Gate("Evidence required", 0, tuple(reasons), gate.gaps, gate.margin, gate.downside_loss, gate.maximum_qualifying_price)
    portfolio = (
        optimize(returns, covariance, policy.target, policy.reserve, candidate_cap=cap)
        if valid_policy(policy) else Optimization("Invalid inputs", False)
    )
    weight = float(portfolio.weights[-1]) if portfolio.weights is not None else 0.0
    if portfolio.status != "Verified":
        reasons.append(f"Portfolio {portfolio.status.lower()}. {portfolio.details}".strip())
    if gate.status == "Evidence required" or portfolio.status in {"Invalid inputs", "Solver failed", "Constraint violation"}:
        action = "Defer the investment decision"
    elif portfolio.status == "Verified" and weight > WEIGHT_TOLERANCE:
        action = "Initiate a direct Deere position"
    else:
        action = "Do not initiate a direct Deere position"
    reasons.append("System approval requires independent data and model review, guarded AI validation and committee authorization.")
    return Assessment(gate, portfolio, returns, covariance, action, "REVISE", weight, tuple(reasons))

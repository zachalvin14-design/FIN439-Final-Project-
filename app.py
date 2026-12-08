"""Meridian committee dashboard entry point and shared analysis state."""
from datetime import date

import numpy as np
import streamlit as st

from ai_review_dashboard import current_review_gate, render_ai_review
from ai_risk_reviewer import prepare_case
from corporate.historical import historical_input_revision, load_historical_valuation
from dashboard import (
    corporate_page, executive, portfolio_page, read_portfolio_policy,
    scenario_page, validation_page,
)
from dashboard_style import brand
from integration import Policy, assess

SECTIONS = (
    "Executive Command Center",
    "Corporate Valuation",
    "Portfolio Construction",
    "Integrated Scenario Analysis",
    "AI Committee Review",
    "Validation and Governance",
)

st.set_page_config(page_title="Meridian Integrated Financial Intelligence", layout="wide")
brand()
st.caption(
    "Zachary Alvin · FIN 439 · Purdue University. OpenAI ChatGPT and Codex assisted with development. "
    "The analysis and final decisions are the student's own. Educational use only. This is not investment advice."
)

section = st.sidebar.radio("Dashboard section", SECTIONS, label_visibility="collapsed")
st.sidebar.header("Committee policy")
policy, risk_free, portfolio_value = read_portfolio_policy(Policy())

# Independent educational sleeve inputs from Phase 2. The optional signal is
# reviewed separately and does not change this annual return vector.
assets = ["Treasury Bills", "Treasury 10-Year Note", "Investment Grade Bonds", "Global Equity", "John Deere (direct)"]
expected_returns = np.array([0.025, 0.040, 0.055, 0.095])
volatility = np.array([0.010, 0.065, 0.085, 0.180])
loadings = np.array([0.05, 0.30, 0.55, 0.70])
correlation = np.outer(loadings, loadings) + np.diag(1 - loadings ** 2)
covariance = np.outer(volatility, volatility) * correlation

decision_date = date.today()
try:
    corporate = load_historical_valuation()
except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
    corporate = None
    st.error(f"Corporate valuation unavailable: {error}")
assessment = assess(corporate, policy, decision_date, expected_returns, covariance)

if section in (SECTIONS[0], SECTIONS[3], SECTIONS[4]):
    case = prepare_case(corporate, assessment, policy, decision_date, model_revision=historical_input_revision())
    review_gate = current_review_gate(case)

if section == SECTIONS[0]:
    executive(corporate, assessment, policy, review_gate, decision_date)
elif section == SECTIONS[1]:
    corporate_page(corporate, assessment.gate, policy, decision_date)
elif section == SECTIONS[2]:
    portfolio_page(assessment, policy, assets, risk_free, portfolio_value)
elif section == SECTIONS[3]:
    scenario_page(assessment, policy, assets, portfolio_value, review_gate)
elif section == SECTIONS[4]:
    render_ai_review(case)
else:
    validation_page(corporate, assessment, policy)

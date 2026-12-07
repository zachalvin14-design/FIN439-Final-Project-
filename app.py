"""Meridian committee dashboard entry point and shared analysis state."""
from datetime import date

import numpy as np
import streamlit as st

from corporate.historical import load_historical_valuation
from dashboard import (
    ai_review, corporate_page, executive, portfolio_page, read_portfolio_policy,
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

if section == SECTIONS[4]:
    ai_review()
else:
    try:
        corporate = load_historical_valuation()
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        corporate = None
        st.error(f"Corporate valuation unavailable: {error}")
    assessment = assess(corporate, policy, date.today(), expected_returns, covariance)
    if section == SECTIONS[0]:
        executive(corporate, assessment, policy)
    elif section == SECTIONS[1]:
        corporate_page(corporate, assessment.gate, policy)
    elif section == SECTIONS[2]:
        portfolio_page(assessment, policy, assets, risk_free, portfolio_value)
    elif section == SECTIONS[3]:
        scenario_page(assessment, policy, assets, portfolio_value)
    else:
        validation_page(corporate, assessment, policy)

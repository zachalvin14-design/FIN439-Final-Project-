"""Presentation of valuations, portfolio results, and committee evidence."""
from dataclasses import replace

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

import analytics
from corporate.historical import historical_valuation_details
from dashboard_style import GOLD, NAVY, SERIES, metrics, plot
from part_two import assess_stress, committee_dashboard, signal_card, stress_dashboard

REPOSITORY = "https://github.com/zachalvin14-design/FIN439-Final-Project-"
REFERENCE_WEIGHTS = np.array([0.10, 0.10, 0.30, 0.50, 0.0])
REFERENCE_WEIGHTS.setflags(write=False)


def read_portfolio_policy(default):
    target = st.sidebar.slider("Minimum Expected Annual Return", 3.5, 8.0, 100 * default.target, 0.5, format="%.1f%%")
    reserve = st.sidebar.slider("Minimum Treasury Reserve", 0, 30, round(100 * default.reserve), format="%d%%")
    with st.sidebar.expander("Direct Deere committee policy"):
        margin = st.number_input("Minimum base margin of safety (%)", 0.0, 100.0, 100 * default.margin_of_safety)
        loss = st.number_input("Maximum modeled downside loss (%)", 0.0, 100.0, 100 * default.downside_limit)
        cap = st.number_input("Maximum direct Deere weight (%)", 0.0, 100.0, 100 * default.deere_cap)
        age = st.number_input("Maximum evidence age (calendar days)", 0, 365, default.max_age_days)
    with st.sidebar.expander("Portfolio reporting assumptions"):
        risk_free = st.number_input("Annual Risk-Free Rate (decimal)", 0.0, 0.10, 0.045, 0.005, format="%.3f")
        value = st.number_input("Portfolio Value ($)", 1000, 1_000_000_000, 100_000_000, 1_000_000)
    policy = replace(default, margin_of_safety=margin / 100, downside_limit=loss / 100,
                     deere_cap=cap / 100, reserve=reserve / 100, target=target / 100, max_age_days=age)
    return policy, risk_free, value


def mandate_status(weights, assessment, policy):
    if weights is None:
        return assessment.portfolio.status
    failures = analytics.mandate_failures(weights, assessment.returns, policy.target, policy.reserve)
    if weights[-1] > assessment.gate.cap + analytics.WEIGHT_TOLERANCE:
        failures.append("Direct Deere cap exceeded")
    return "FAIL: " + "; ".join(failures) if failures else "PASS"


def portfolio_row(name, weights, assessment, policy, risk_free):
    expected = analytics.portfolio_return(weights, assessment.returns)
    volatility = analytics.portfolio_volatility(weights, assessment.covariance)
    return {
        "Portfolio": name,
        "Expected Return": expected,
        "Annual Volatility": volatility,
        "Sharpe Ratio": (expected - risk_free) / volatility if volatility > 0 else np.nan,
        "Treasury Reserve": analytics.treasury_reserve(weights),
        "Active Mandate Verdict (Gross)": mandate_status(weights, assessment, policy),
    }


def portfolio_warning(assessment):
    portfolio = assessment.portfolio
    if portfolio.status == "Infeasible":
        st.warning(f"Infeasible mandate. {portfolio.details} Lower the return target or Treasury floor to reassess.")
    elif portfolio.weights is None:
        st.error(f"Optimization unavailable. {portfolio.status}. {portfolio.details}")


def deere_metrics(assessment):
    allowed = assessment.gate.cap if assessment.portfolio.weights is not None else 0.0
    metrics(("Permitted direct Deere cap", f"{allowed:.1%}"),
            ("Proposed direct Deere weight", f"{assessment.proposed_weight:.1%}"))


def history_caption(corporate):
    st.caption(
        f"Historical close {corporate.price_as_of:%b %d, %Y} · DCF as of {corporate.as_of:%b %d, %Y} · "
        "[ChartExchange historical prices](https://chartexchange.com/symbol/nyse-de/historical/)"
    )


def executive(corporate, assessment, policy):
    st.header("Executive Command Center")
    st.caption("One-year portfolio decision · Historical corporate evidence · Illustrative portfolio assumptions")
    left, right = st.columns(2)
    with left.container(border=True):
        st.caption("INVESTMENT ACTION")
        st.subheader(assessment.investment_action)
        st.write(f"Direct Deere eligibility **{assessment.gate.status}**")
    with right.container(border=True):
        st.caption("SYSTEM GOVERNANCE")
        st.subheader(assessment.governance_action)
        st.write("Decision-use review pending")
    if corporate is not None:
        gap = assessment.gate.gaps
        metrics(("Historical Deere close", f"${corporate.price:,.2f}"),
                ("Base intrinsic value", f"${corporate.base:,.2f}"),
                ("Base valuation gap", f"{gap[1]:+.2%}" if gap is not None else "Unavailable"),
                ("WACC", f"{corporate.wacc:.4%}"))
        history_caption(corporate)
    deere_metrics(assessment)
    weights = assessment.portfolio.weights
    row = portfolio_row("Optimized Portfolio", weights, assessment, policy, 0) if weights is not None else None
    metrics(("Expected Annual Return", f"{row['Expected Return']:.2%}" if row else "Unavailable"),
            ("Annual Volatility", f"{row['Annual Volatility']:.2%}" if row else "Unavailable"),
            ("Treasury Reserve", f"{row['Treasury Reserve']:.2%}" if row else "Unavailable"),
            ("Portfolio mandate", row["Active Mandate Verdict (Gross)"] if row else assessment.portfolio.status))
    portfolio_warning(assessment)
    st.subheader("Decision rationale")
    for reason in assessment.reasons:
        st.write(reason)
    st.subheader("Reversal conditions")
    st.write(
        "Refresh the price and valuation evidence, verify compatible one-year Deere risk and return inputs, "
        "and rerun both economic thresholds and the portfolio constraints. The optimizer may select zero direct "
        "weight after eligibility clears. Governance approval also requires independent validation and human sign-off."
    )


def corporate_page(corporate, gate, policy):
    st.header("Corporate Valuation")
    if corporate is None:
        st.info("Valuation analysis requires the historical source inputs.")
        return
    history_caption(corporate)
    st.caption("USD per share · FY2026 stub, FY2027–2031 forecasts, and terminal value")
    metrics(("WACC", f"{corporate.wacc:.4%}"),
            ("Base margin of safety", f"{gate.margin:.2%}" if gate.margin is not None else "Unavailable"),
            ("Modeled downside loss", f"{gate.downside_loss:.2%}" if gate.downside_loss is not None else "Unavailable"))
    frame = pd.DataFrame({
        "Scenario": ["Downside", "Base", "Upside"],
        "Intrinsic value ($/share)": [corporate.downside, corporate.base, corporate.upside],
    })
    if gate.gaps is not None:
        frame["Gap vs. historical price"] = [f"{gap:+.2%}" for gap in gate.gaps]
    fig = px.bar(frame, x="Scenario", y="Intrinsic value ($/share)", title="Intrinsic value and historical close",
                 color="Scenario", color_discrete_sequence=[SERIES[1], NAVY, GOLD])
    fig.update_layout(showlegend=False, height=340)
    fig.update_yaxes(range=[0, max(corporate.price, corporate.upside) * 1.2], tickprefix="$")
    fig.add_hline(y=corporate.price, line_color=GOLD, line_dash="dash",
                  annotation_text=f"Historical close ${corporate.price:,.2f}", annotation_position="top left")
    plot(fig)
    st.dataframe(frame.style.format({"Intrinsic value ($/share)": "${:,.2f}"}), hide_index=True, width="stretch")
    st.subheader("Economic eligibility")
    st.write(f"Minimum base margin **{policy.margin_of_safety:.0%}** · "
             f"Maximum modeled downside loss **{policy.downside_limit:.0%}**")
    if gate.maximum_qualifying_price is not None:
        st.metric("Economic price ceiling at unchanged DCF scenarios", f"${gate.maximum_qualifying_price:,.2f}", border=True)
    st.caption("Both economic thresholds must pass. Direct allocation also requires dated evidence, compatible risk inputs, and a feasible mandate.")
    st.write(" · ".join(corporate.assumptions))
    try:
        bridge, sensitivity = historical_valuation_details()
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        st.warning(f"DCF bridge and sensitivity unavailable: {error}")
        return

    st.subheader("Base-case enterprise-to-equity bridge")
    st.caption("Equipment Operations FCFF is discounted using WACC. Terminal cash flow reflects normalized reinvestment.")
    components = [
        ("Present value of forecast cash flow", bridge["pv_forecast"]),
        ("Present value of terminal cash flow", bridge["pv_terminal"]),
        ("Equipment Operations enterprise value", bridge["equipment_ev"]),
        ("Less Equipment Operations net debt", -bridge["equipment_net_debt"]),
        ("Add intercompany receivable", bridge["intercompany_receivable"]),
        ("Add Financial Services equity value", bridge["fs_equity"]),
        ("Less other claims", -bridge["other_claims"]),
        ("Estimated equity value", bridge["equity"]),
    ]
    details = pd.DataFrame(components, columns=["Component", "USD millions"])
    st.dataframe(details.style.format({"USD millions": "{:,.1f}"}), hide_index=True, width="stretch")
    st.caption(f"Terminal value is {bridge['terminal_share']:.1%} of Equipment Operations enterprise value. "
               "The share-count proxy and Financial Services value remain material limitations.")
    st.subheader("WACC and terminal-growth sensitivity")
    sensitivity = pd.DataFrame(sensitivity, columns=["WACC", "Terminal growth", "USD/share"])
    grid = sensitivity.pivot(index="WACC", columns="Terminal growth", values="USD/share")
    figure = go.Figure(go.Heatmap(
        x=[f"{g:.1%}" for g in grid.columns], y=[f"{w:.4%}" for w in grid.index],
        z=grid.to_numpy(), colorscale=[[0, "#EDF2F7"], [1, "#91ACCA"]],
        texttemplate="$%{z:.2f}", showscale=False,
        hovertemplate="Growth %{x}<br>WACC %{y}<br>Value $%{z:.2f}<extra></extra>",
    ))
    figure.update_layout(height=320, xaxis_title="Terminal growth", yaxis_title="WACC")
    plot(figure)
    st.caption("This sensitivity holds the base operating forecast fixed. Valuation gaps measure price versus intrinsic value. The downside scenario describes modeled exposure.")
    st.markdown(f"[Financial sources and dates]({REPOSITORY}/blob/main/corporate/sources.json) · "
                f"[Field-level source map]({REPOSITORY}/blob/main/corporate/source_map.csv)")


def portfolio_page(assessment, policy, assets, risk_free, portfolio_value):
    st.header("Portfolio Construction")
    st.caption("One-year gross modeled metrics · Independent educational assumptions")
    deere_metrics(assessment)
    portfolio_warning(assessment)
    st.write(f"Long-only and fully invested · Treasury floor **{policy.reserve:.1%}** · "
             f"Gross annual return target **{policy.target:.1%}**")
    vol = np.sqrt(np.diag(assessment.covariance))
    inverse = 1 / vol[:-1]
    portfolios = {
        "Benchmark": REFERENCE_WEIGHTS,
        "Equal Weight": np.array([0.25, 0.25, 0.25, 0.25, 0.0]),
        "Inverse Volatility": np.append(inverse / inverse.sum(), 0.0),
    }
    weights = assessment.portfolio.weights
    if weights is not None:
        portfolios["Optimized Portfolio"] = weights
        active = portfolio_row("Optimized Portfolio", weights, assessment, policy, risk_free)
        metrics(("Expected Annual Return", f"{active['Expected Return']:.2%}"),
                ("Annual Volatility", f"{active['Annual Volatility']:.2%}"),
                ("Sharpe Ratio", f"{active['Sharpe Ratio']:.3f}"),
                ("Treasury Reserve", f"{active['Treasury Reserve']:.2%}"))
        allocation = pd.DataFrame({"Asset Class": assets, "Portfolio Weight": weights,
                                   "Dollar Allocation": weights * portfolio_value})
        fig = px.bar(allocation, y="Asset Class", x="Portfolio Weight", orientation="h",
                     color="Asset Class", color_discrete_sequence=SERIES, title="Optimized allocation")
        fig.update_layout(height=330, showlegend=False)
        fig.update_xaxes(tickformat=".0%")
        fig.update_yaxes(autorange="reversed", title=None)
        fig.update_traces(hovertemplate="%{y}<br>%{x:.2%}<extra></extra>")
        plot(fig)
        st.dataframe(allocation.style.format({"Portfolio Weight": "{:.2%}", "Dollar Allocation": "${:,.2f}"}),
                     hide_index=True, width="stretch")
    st.caption("A zero direct Deere weight can coexist with indirect exposure through diversified holdings.")

    st.subheader("Reference portfolios and mandate checks")
    comparison = pd.DataFrame([portfolio_row(name, w, assessment, policy, risk_free) for name, w in portfolios.items()])
    st.dataframe(comparison.style.format({"Expected Return": "{:.2%}", "Annual Volatility": "{:.2%}",
                                        "Sharpe Ratio": "{:.3f}", "Treasury Reserve": "{:.2%}"}, na_rep="—"),
                 width="stretch", hide_index=True)
    st.caption(f"Sharpe uses the modeled gross annual excess return over a {risk_free:.2%} annual risk-free rate, "
               "divided by annual volatility. The benchmark is an illustrative reference using the same sleeve assumptions.")
    risk_chart = px.scatter(comparison, x="Annual Volatility", y="Expected Return", color="Portfolio",
                            color_discrete_sequence=SERIES, title="Risk and expected return",
                            hover_data={"Annual Volatility": ":.2%", "Expected Return": ":.2%"})
    risk_chart.update_traces(marker_size=12)
    risk_chart.update_xaxes(tickformat=".1%")
    risk_chart.update_yaxes(tickformat=".1%")
    plot(risk_chart)
    all_allocations = pd.DataFrame([
        {"Portfolio": name, "Asset Class": asset, "Weight": weight}
        for name, w in portfolios.items() for asset, weight in zip(assets, w)
    ])
    allocation_chart = px.bar(all_allocations, x="Portfolio", y="Weight", color="Asset Class",
                              color_discrete_sequence=SERIES, title="Allocation comparison",
                              hover_data={"Weight": ":.2%"})
    allocation_chart.update_yaxes(tickformat=".0%")
    plot(allocation_chart)
    with st.expander("Investment universe and exports"):
        universe = pd.DataFrame({"Asset Class": assets,
                                 "Expected annual return": np.append(assessment.returns[:-1], np.nan),
                                 "Annual volatility": np.append(vol[:-1], np.nan)})
        st.dataframe(universe.style.format({"Expected annual return": "{:.2%}", "Annual volatility": "{:.2%}"}, na_rep="Unavailable"),
                     hide_index=True, width="stretch")
        st.caption("The four sleeves use educational assumptions. Compatible one-year Deere risk and return inputs remain unavailable.")
        st.download_button("Download portfolio comparison", comparison.to_csv(index=False),
                           "portfolio_comparison.csv", "text/csv", on_click="ignore")
        st.download_button("Download portfolio allocations", all_allocations.to_csv(index=False),
                           "portfolio_allocations.csv", "text/csv", on_click="ignore")


def scenario_page(assessment, policy, assets, portfolio_value):
    st.header("Integrated Scenario Analysis")
    st.markdown(
        "**Corporate valuation → Eligibility assessment → Deere allocation constraint → "
        "Portfolio optimization → Committee recommendation**"
    )
    deere_metrics(assessment)
    st.write(f"Portfolio optimization **{assessment.portfolio.status}** · "
             f"Investment action **{assessment.investment_action}**")
    st.caption("Use the sidebar policy controls to reassess the active mandate. "
               "Changing policy thresholds alone cannot clear missing Deere evidence.")
    st.subheader("Synthetic cross-component validation")
    st.caption("Previously executed software tests using synthetic risk and return inputs. These cases do not describe Deere forecasts.")
    cases = pd.DataFrame([
        ("9.2% target · Deere prohibited", "0% direct cap", "Infeasible"),
        ("9.2% target · same inputs after qualifying valuation", "5% direct cap", "Feasible"),
        ("11.0% target · qualifying valuation", "5% direct cap", "Infeasible"),
        ("Incompatible Deere covariance", "Non-positive-semidefinite covariance", "Evidence required · cap 0%"),
    ], columns=["Known-answer case", "Input or constraint", "Verified result"])
    st.dataframe(cases, width="stretch", hide_index=True)
    st.caption("The formal Locked Changed-Input Record remains pending the student's committed AI-off prediction.")

    signal = signal_card()
    vol = np.sqrt(np.diag(assessment.covariance))
    denominator = np.outer(vol, vol)
    correlation = np.divide(assessment.covariance, denominator, out=np.eye(len(assets)), where=denominator > 0)
    rows, instability = assess_stress(
        assessment.returns, vol, correlation, policy.target, policy.reserve,
        assessment.portfolio.weights, REFERENCE_WEIGHTS, assets, portfolio_value, candidate_cap=assessment.gate.cap,
    )
    stress_dashboard(rows, assets)
    with st.expander("Portfolio stress readiness diagnostics"):
        committee_dashboard(assessment.portfolio, assessment.returns, signal, rows, instability, policy.target, policy.reserve)


def ai_review():
    st.header("AI Committee Review")
    st.info("Implementation and validation pending. This interface does not run an AI review.")
    st.markdown(
        """
        The planned guarded review will assess qualitative evidence independently of the financial calculations.

        - Identify unsupported assumptions and incomplete source evidence.
        - Surface contradictions between narrative claims and validated model outputs.
        - Tie material risks to documented evidence and flag uncertainty for review.
        - Require human review of the output before it informs the committee.
        """
    )
    st.caption("Purdue GenAI Studio integration is scheduled for Phase 4. The current dashboard recommendations come from the financial decision engine.")


def validation_page(corporate, assessment, policy):
    st.header("Validation and Governance")
    st.subheader("Current model checks")
    checks = "Passed internally" if corporate is not None and corporate.model_validated else "Unavailable"
    metrics(("Historical Deere model checks", checks),
            ("Active portfolio mandate", mandate_status(assessment.portfolio.weights, assessment, policy)),
            ("System governance", assessment.governance_action))
    st.write(
        "Deere internal checks cover statement articulation, synthetic perpetuity, source arithmetic, "
        "DCF direction and terminal boundaries. The optimizer verifies full investment, long-only weights, "
        "Treasury reserve, expected return, and the direct Deere cap."
    )
    st.subheader("Recorded Phase 2 evidence")
    st.write("The standalone Phase 2 export passed 32 tests. The original Meridian regression suite passed 32 tests, "
             "and the original Deere suite passed seven. The integrated feasibility and risk contradictions are shown in Integrated Scenario Analysis.")
    st.subheader("Data provenance and reuse")
    st.write(
        "Project 1 supplies the corporate forecast, dated DCF, and equity bridge. Project 2 supplies the "
        "minimum-variance optimizer, mandate checks, and scenario stress engine. Deere valuation evidence is historical. "
        "Portfolio inputs are educational and lack empirical estimates for a direct Deere position."
    )
    st.subheader("Conditions for decision-use approval")
    st.markdown(
        """
        - Verify corporate source inputs and obtain dated, compatible price, return, and risk evidence.
        - Complete independent benchmark validation and a partner cold run.
        - Record the student's AI-off prediction on GitHub before executing the formal Locked Changed-Input test.
        - Implement and independently validate guarded AI review. Obtain human committee approval.
        """
    )
    for title, file in (
        ("Phase 2 baseline evidence", "phase-2-validation.md"),
        ("Phase 3 dashboard validation", "phase-3-validation.md"),
        ("Reuse and source provenance", "reuse-and-provenance.md"),
        ("Financial assumptions", "financial-assumptions.md"),
        ("Official capstone requirements", "capstone-requirements.md"),
    ):
        st.markdown(f"[{title}]({REPOSITORY}/blob/main/docs/{file})")

"""Presentation of valuations, portfolio results, and committee evidence."""
from dataclasses import replace
from datetime import date

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

import analytics
from ai_review_dashboard import investment_action
from corporate.historical import historical_valuation_details
from dashboard_style import GOLD, NAVY, SERIES, metrics, plot
from part_two import assess_stress, committee_dashboard, signal_card, stress_dashboard

REPOSITORY = "https://github.com/zachalvin14-design/FIN439-Final-Project-"
PREDICTION_SHA = "aa1d8d3a890403522d68c405855706cc14be82dc"
RESULTS_SHA = "dc6ae4616ea48546716fbdf4d938e4d8069b3622"
PREDICTION_URL = f"{REPOSITORY}/commit/{PREDICTION_SHA}"
RESULTS_URL = f"{REPOSITORY}/commit/{RESULTS_SHA}"
ANALYSIS_URL = f"{REPOSITORY}/blob/{RESULTS_SHA}/docs/experiments/reference-price-results/ANALYSIS.md"
CHRONOLOGY_WORKSHEET_URL = f"{REPOSITORY}/blob/main/docs/ai-challenge-review-worksheet.md"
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
    portfolio = assessment.portfolio
    actual = (f"{portfolio.weights[-1]:.2%}"
              if portfolio.status == "Verified" and portfolio.weights is not None else "Unavailable")
    metrics(("Permitted direct Deere cap", f"{assessment.gate.cap:.2%}"),
            ("Actual optimized Deere weight", actual))


def freshness_status(corporate, policy, decision_date):
    dates = (corporate.as_of, corporate.price_as_of)
    if any(type(value) is not date for value in dates):
        return "Unavailable · missing or invalid date"
    ages = [(decision_date - value).days for value in dates]
    if min(ages) < 0:
        return "Future-dated evidence"
    oldest = max(ages)
    status = "Within policy" if oldest <= policy.max_age_days else "Stale"
    return f"{status} · oldest evidence {oldest} days; maximum {policy.max_age_days}"


def history_caption(corporate):
    st.caption(
        f"Historical reference close {corporate.price_as_of:%Y-%m-%d} · "
        f"Historical valuation date {corporate.as_of:%Y-%m-%d} · "
        "[ChartExchange historical prices](https://chartexchange.com/symbol/nyse-de/historical/)"
    )


def historical_experiment():
    st.subheader("Formal historical sensitivity · Completed")
    st.write(
        r"The reference price fell from \$676.08 to \$540.86. Eight of eight grouped predictions were confirmed. "
        "The effective cap and actual direct Deere weight stayed at 0%. The investment action remained "
        "**Defer the investment decision** and system governance remained **REVISE**."
    )
    st.caption(
        "The assessment date was fixed at September 1, 2026. The price change improved valuation diagnostics "
        "while the allocation bound stayed fixed, so the historical run demonstrated no binding allocation change."
    )
    st.markdown(
        f"[Prediction lock `{PREDICTION_SHA}`]({PREDICTION_URL}) · "
        f"[Published results commit `{RESULTS_SHA}`]({RESULTS_URL}) · [Results and analysis]({ANALYSIS_URL})"
    )


def executive(corporate, assessment, policy, review_gate, decision_date):
    st.header("Executive Command Center")
    st.caption("One-year portfolio decision · Historical corporate evidence · Illustrative portfolio assumptions")
    st.write(f"Current assessment date **{decision_date:%Y-%m-%d}**")
    left, right = st.columns(2)
    with left.container(border=True):
        st.caption("INVESTMENT ACTION")
        st.subheader(investment_action(assessment, review_gate))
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
        verification = "Verified" if corporate.source_verified else "Unverified"
        st.write(f"Source verification **{verification}** · Data freshness **{freshness_status(corporate, policy, decision_date)}**")
        st.caption(
            "The dashboard tests freshness against the current assessment date. The completed historical experiment "
            "used September 1, 2026 for both cases, so current assessments can add freshness warnings."
        )
    else:
        st.write("Historical valuation, source verification, and data freshness are unavailable.")
    deere_metrics(assessment)
    weights = assessment.portfolio.weights
    row = portfolio_row("Optimized Portfolio", weights, assessment, policy, 0) if weights is not None else None
    metrics(("Expected Gross Annual Return", f"{row['Expected Return']:.2%}" if row else "Unavailable"),
            ("Annual Volatility", f"{row['Annual Volatility']:.2%}" if row else "Unavailable"),
            ("Treasury Reserve", f"{row['Treasury Reserve']:.2%}" if row else "Unavailable"),
            ("Portfolio mandate", row["Active Mandate Verdict (Gross)"] if row else assessment.portfolio.status))
    portfolio_warning(assessment)
    st.caption(f"Qualitative advancement · {review_gate.status}. {review_gate.reason}")
    st.subheader("Decision rationale")
    for reason in assessment.reasons:
        st.write(reason)
    st.subheader("Reversal conditions")
    st.write(
        "Refresh the price and valuation evidence, verify compatible one-year Deere risk and return inputs, "
        "and rerun both economic thresholds and the portfolio constraints. The optimizer may select zero direct "
        "weight after eligibility clears. Governance approval also requires independent validation and human sign-off."
    )


def corporate_page(corporate, gate, policy, decision_date):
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
    st.subheader("Financial policy thresholds")
    st.caption(f"Assessment date {decision_date:%Y-%m-%d}")
    if gate.maximum_qualifying_price is not None:
        st.metric("Economic price ceiling at unchanged DCF scenarios", f"${gate.maximum_qualifying_price:,.2f}", border=True)
    margin_failed = "Base margin of safety is below policy." in gate.reasons
    downside_failed = "Modeled downside loss exceeds policy." in gate.reasons
    price_ceiling = gate.maximum_qualifying_price
    st.table(pd.DataFrame([
        ("Base margin of safety", f"{gate.margin:.2%}" if gate.margin is not None else "Unavailable",
         f"At least {policy.margin_of_safety:.2%}", ("Below minimum" if margin_failed else "Pass")
         if gate.margin is not None else "Unavailable"),
        ("Modeled downside loss", f"{gate.downside_loss:.2%}" if gate.downside_loss is not None else "Unavailable",
         f"At most {policy.downside_limit:.2%}", ("Above maximum" if downside_failed else "Pass")
         if gate.downside_loss is not None else "Unavailable"),
        ("Historical reference price", f"${corporate.price:,.2f}",
         f"At most ${price_ceiling:,.2f}" if price_ceiling is not None else "Unavailable",
         ("Above ceiling" if corporate.price > price_ceiling else "Within ceiling")
         if price_ceiling is not None else "Unavailable"),
        ("Source verification", "Verified" if corporate.source_verified else "Unverified", "Verified sources",
         "Pass" if corporate.source_verified else "Evidence required"),
        ("Data freshness", freshness_status(corporate, policy, decision_date),
         f"Both dates within {policy.max_age_days} calendar days", "See observed status"),
    ], columns=["Check", "Observed", "Policy", "Status"]))
    with st.expander("How the valuation metrics are calculated"):
        st.markdown(
            "- **Scenario valuation gap** = (scenario intrinsic value − price) ÷ price.\n"
            "- **Base margin of safety** = (base intrinsic value − price) ÷ base intrinsic value.\n"
            "- **Modeled downside loss** = max(0, (price − downside intrinsic value) ÷ price). "
            "It measures loss under the downside valuation scenario.\n\n"
            "Direct allocation also requires dated evidence, compatible risk inputs, and a feasible portfolio."
        )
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
        "Illustrative reference allocation": REFERENCE_WEIGHTS,
        "Equal Weight": np.array([0.25, 0.25, 0.25, 0.25, 0.0]),
        "Inverse Volatility": np.append(inverse / inverse.sum(), 0.0),
    }
    weights = assessment.portfolio.weights
    if weights is not None:
        portfolios["Optimized Portfolio"] = weights
        active = portfolio_row("Optimized Portfolio", weights, assessment, policy, risk_free)
        metrics(("Expected Gross Annual Return", f"{active['Expected Return']:.2%}"),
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
    st.write(
        "The reserve counts Treasury Bills and Treasury 10-Year Notes. Bills have short maturities. "
        "The 10-year sleeve carries duration exposure and can lose market value when yields rise. "
        "Reserve eligibility is a portfolio rule, while liquidity and price stability depend on the instrument."
    )
    st.caption(
        "Portfolio feasibility means the modeled weights satisfy the active gross mandate. "
        "Net first-year stress results include modeled trading costs and appear in Integrated Scenario Analysis. "
        "Investment authorization requires the separate committee process."
    )
    st.caption("A zero direct Deere weight can coexist with indirect exposure through diversified holdings.")

    st.subheader("Reference portfolios and mandate checks")
    comparison = pd.DataFrame([portfolio_row(name, w, assessment, policy, risk_free) for name, w in portfolios.items()])
    st.dataframe(comparison.style.format({"Expected Return": "{:.2%}", "Annual Volatility": "{:.2%}",
                                        "Sharpe Ratio": "{:.3f}", "Treasury Reserve": "{:.2%}"}, na_rep="—"),
                 width="stretch", hide_index=True)
    st.caption(f"Sharpe uses the modeled gross annual excess return over a {risk_free:.2%} annual risk-free rate, "
               "divided by annual volatility. The reference allocation uses the same illustrative inputs and has no observed benchmark return series.")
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


def scenario_page(assessment, policy, assets, portfolio_value, review_gate):
    st.header("Integrated Scenario Analysis")
    st.markdown(
        "**Corporate valuation → Eligibility assessment → Deere allocation constraint → "
        "Portfolio optimization → Committee recommendation**"
    )
    deere_metrics(assessment)
    st.write(f"Portfolio optimization **{assessment.portfolio.status}** · "
             f"Investment action **{investment_action(assessment, review_gate)}** · "
             f"System governance **{assessment.governance_action}**")
    st.caption("Use the sidebar policy controls to reassess the active mandate. "
               "Changing policy thresholds alone cannot clear missing Deere evidence.")
    historical_experiment()
    st.subheader("Synthetic cross-component validation")
    st.write(
        "Valuation thresholds and source checks determine corporate eligibility. Compatible Deere risk evidence "
        "is also required before the optimizer can receive a positive direct Deere upper bound. "
        "The synthetic 9.2% case demonstrates a binding feasible-set response and a positive optimized weight."
    )
    st.caption("Previously executed software tests using synthetic risk and return inputs. These cases do not describe Deere forecasts.")
    cases = pd.DataFrame([
        ("9.2% target · Deere prohibited", "0% direct cap", "Infeasible"),
        ("9.2% target · same inputs after qualifying valuation", "5% direct cap", "Feasible"),
        ("11.0% target · qualifying valuation", "5% direct cap", "Infeasible"),
        ("Incompatible Deere covariance", "Non-positive-semidefinite covariance", "Evidence required · cap 0%"),
    ], columns=["Known-answer case", "Input or constraint", "Verified result"])
    st.dataframe(cases, width="stretch", hide_index=True)
    st.subheader("Portfolio stress diagnostics")
    st.caption("These modeled scenarios apply the active allocation bound and show first-year trading-cost effects. "
               "Stress readiness is separate from the investment action and system governance recommendation.")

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
    historical_experiment()
    st.subheader("Evidence and requirements status")
    st.caption("Automated tests check implementation and reproducibility. Independent human reviewers verify sources, assumptions, and decisions.")
    rows = [
        ("Automated validation", "Phase 7D · 141 local / 112 public passed", "Development", "—",
         "Obtain an independent human cold run",
         f"{REPOSITORY}/commit/d68463403cd2087caae1eb427a0ef6795aa5fd37"),
        ("Dashboard presentation", "Six views inspected via AI-assisted screenshots", "Student and AI assistance", "—",
         "Interactive and narrow-screen checks and student sign-off remain open",
         f"{REPOSITORY}/blob/main/docs/student-dashboard-acceptance.md"),
        ("Formal experiment", "Completed and published", "Student and development", "2026-12-08",
         "Retain the locked record", ANALYSIS_URL),
        ("AI chronology challenge", "Student source verification signed", "Student", "2026-12-08",
         "Archived advancement remains blocked; independent financial review is separate", CHRONOLOGY_WORKSHEET_URL),
        ("Independent sources and model", "Pending", "Independent reviewer", "—",
         "Tie out filings and price; review assumptions and benchmark optimization",
         f"{REPOSITORY}/blob/{RESULTS_SHA}/docs/financial-assumptions.md"),
        ("External cold run", "Pending", "External reviewer", "—", "Install and run from the public README",
         f"{REPOSITORY}/blob/main/README.md"),
        ("Official assignment, rubric and student checklist", "Obtained and reconciled in Phase 7D", "Student and development", "—",
         "Complete the open items in the official submission checklist",
         f"{REPOSITORY}/blob/main/docs/rubric-evidence-crosswalk.md"),
        ("Original instructor exception evidence", "Pending", "Student and instructor", "—",
         "Obtain original instructor authorization or confirmation and clarify rubric treatment", PREDICTION_URL),
        ("Academic decision and submission package", "Drafts prepared", "Student", "—",
         "Review and accept the recommendation; finish videos, transcripts and final submission links",
         f"{REPOSITORY}/blob/main/docs/capstone-requirements.md"),
    ]
    evidence = pd.DataFrame(rows, columns=["Activity", "Status", "Responsible party", "Date", "Remaining action", "Evidence"])
    st.dataframe(
        evidence, width="stretch", hide_index=True,
        column_config={
            "Activity": st.column_config.TextColumn(width=290),
            "Status": st.column_config.TextColumn(width=320),
            "Responsible party": st.column_config.TextColumn(width=180),
            "Date": st.column_config.TextColumn(width=105),
            "Remaining action": st.column_config.TextColumn(width=420),
            "Evidence": st.column_config.LinkColumn(width=125, display_text="Open evidence"),
        },
    )
    st.caption("Scroll horizontally to the Evidence column to open source links.")
    st.caption(
        "Phase 7D passed 141 local tests and 112 publicly runnable tests. "
        "The local total includes 29 ignored legacy cases."
    )
    st.caption(
        "Academic submission requires the student's two-part recommendation. No live board, committee signature "
        "or scheduled defense is required. Explicit committee authorization is required before any real-world investment use."
    )

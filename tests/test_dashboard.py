import pytest
from streamlit.testing.v1 import AppTest


SECTIONS = (
    "Executive Command Center",
    "Corporate Valuation",
    "Portfolio Construction",
    "Integrated Scenario Analysis",
    "AI Committee Review",
    "Validation and Governance",
)


@pytest.fixture
def dashboard():
    app = AppTest.from_file("app.py", default_timeout=15).run()
    assert not app.exception
    return app


def metric(app, label):
    return next(item.value for item in app.metric if item.label == label)


def select(app, section):
    app.radio[0].set_value(section).run()
    assert not app.exception
    assert app.header[0].value == section


@pytest.mark.parametrize("section", SECTIONS)
def test_each_dashboard_section_renders(dashboard, section):
    assert tuple(dashboard.radio[0].options) == SECTIONS
    select(dashboard, section)
    if section == "AI Committee Review":
        assert any("Implementation and validation pending" in item.value for item in dashboard.info)
    elif section == "Integrated Scenario Analysis":
        cases = next(table.value for table in dashboard.dataframe if "Known-answer case" in table.value)
        assert cases["Verified result"].tolist() == ["Infeasible", "Feasible", "Infeasible", "Evidence required · cap 0%"]


def test_default_integrated_dashboard(dashboard):
    assert dashboard.header[0].value == SECTIONS[0]
    assert "Defer the investment decision" in [item.value for item in dashboard.subheader]
    assert "REVISE" in [item.value for item in dashboard.subheader]
    assert metric(dashboard, "Permitted direct Deere cap") == "0.0%"
    assert metric(dashboard, "Proposed direct Deere weight") == "0.0%"
    assert metric(dashboard, "Historical Deere close") == "$676.08"
    assert metric(dashboard, "Base intrinsic value") == "$283.93"
    assert metric(dashboard, "Base valuation gap") == "-58.00%"
    assert metric(dashboard, "WACC") == "9.6705%"
    assert metric(dashboard, "Portfolio mandate") == "PASS"
    select(dashboard, SECTIONS[1])
    assert dashboard.dataframe[0].value["Intrinsic value ($/share)"].tolist() == pytest.approx(
        [198.964133, 283.933593, 345.505870], abs=1e-6, rel=0,
    )
    assert len(dashboard.get("plotly_chart")) == 2
    assert metric(dashboard, "Base margin of safety") == "-138.11%"
    assert metric(dashboard, "Modeled downside loss") == "70.57%"
    select(dashboard, SECTIONS[2])
    comparison = next(item.value for item in dashboard.dataframe if "Portfolio" in item.value)
    optimized = comparison.loc[comparison["Portfolio"] == "Optimized Portfolio"].iloc[0]
    assert optimized["Expected Return"] == pytest.approx(0.065)
    assert optimized["Annual Volatility"] == pytest.approx(0.086747954729, abs=1e-8)
    assert optimized["Treasury Reserve"] == pytest.approx(0.221845638853, abs=1e-8)
    assert optimized["Active Mandate Verdict (Gross)"] == "PASS"
    allocation = next(item.value for item in dashboard.dataframe if "Portfolio Weight" in item.value)
    assert allocation["Portfolio Weight"].tolist() == pytest.approx(
        [0.0, 0.221845638853, 0.444962246577, 0.333192114570, 0.0], abs=1e-8,
    )


def test_policy_controls_update_dependent_pages(dashboard):
    dashboard.slider[1].set_value(25).run()
    assert not dashboard.exception
    assert metric(dashboard, "Treasury Reserve") == "25.00%"
    select(dashboard, SECTIONS[2])
    assert metric(dashboard, "Treasury Reserve") == "25.00%"
    assert metric(dashboard, "Proposed direct Deere weight") == "0.0%"
    select(dashboard, SECTIONS[1])
    assert metric(dashboard, "Economic price ceiling at unchanged DCF scenarios") == "$241.34"
    margin = next(item for item in dashboard.number_input if item.label == "Minimum base margin of safety (%)")
    margin.set_value(25.0).run()
    assert not dashboard.exception
    assert metric(dashboard, "Economic price ceiling at unchanged DCF scenarios") == "$212.95"


def test_infeasible_mandate_leaves_no_direct_weight(dashboard):
    dashboard.slider[0].set_value(8.0)
    dashboard.slider[1].set_value(30)
    dashboard.run()
    assert not dashboard.exception
    assert any("Infeasible mandate" in item.value for item in dashboard.warning)
    assert metric(dashboard, "Proposed direct Deere weight") == "0.0%"
    assert metric(dashboard, "Expected Annual Return") == "Unavailable"
    select(dashboard, SECTIONS[2])
    assert not any("Portfolio Weight" in item.value for item in dashboard.dataframe)


def test_missing_corporate_source_defers(monkeypatch):
    import corporate.historical

    def unavailable():
        raise FileNotFoundError("fixture")

    monkeypatch.setattr(corporate.historical, "load_historical_valuation", unavailable)
    app = AppTest.from_file("app.py", default_timeout=15).run()
    assert not app.exception
    assert any("Corporate valuation unavailable" in error.value for error in app.error)
    assert "Defer the investment decision" in [item.value for item in app.subheader]
    assert metric(app, "Permitted direct Deere cap") == "0.0%"
    select(app, SECTIONS[1])
    assert not app.dataframe

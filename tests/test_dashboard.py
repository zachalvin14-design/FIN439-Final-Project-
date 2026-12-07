import pytest
from streamlit.testing.v1 import AppTest


@pytest.fixture
def dashboard():
    app = AppTest.from_file("app.py", default_timeout=15).run()
    assert not app.exception
    return app


def metric(app, label):
    return next(item.value for item in app.metric if item.label == label)


def test_default_integrated_dashboard(dashboard):
    assert dashboard.header[0].value.startswith("1. Corporate valuation")
    assert "Defer the investment decision" in [item.value for item in dashboard.subheader]
    assert any("System governance **REVISE**" in item.value for item in dashboard.markdown)
    assert metric(dashboard, "Permitted direct Deere cap") == "0.0%"
    assert metric(dashboard, "Proposed direct Deere weight") == "0.0%"
    assert dashboard.dataframe[0].value["Intrinsic value ($/share)"].tolist() == pytest.approx(
        [198.964133, 283.933593, 345.505870],
    )
    comparison = next(item.value for item in dashboard.dataframe if "Portfolio" in item.value)
    optimized = comparison.loc[comparison["Portfolio"] == "Optimized Portfolio"].iloc[0]
    assert optimized["Expected Return"] == pytest.approx(0.065)
    assert optimized["Treasury Reserve"] >= 0.03 - 1e-8
    assert optimized["Active Mandate Verdict (Gross)"] == "PASS"


def test_infeasible_mandate_leaves_no_direct_weight(dashboard):
    dashboard.slider[0].set_value(8.0)
    dashboard.slider[1].set_value(30)
    dashboard.run()
    assert not dashboard.exception
    assert any("Infeasible mandate" in item.value for item in dashboard.warning)
    assert metric(dashboard, "Proposed direct Deere weight") == "0.0%"


def test_missing_corporate_source_defers(monkeypatch):
    import corporate.historical

    def unavailable():
        raise FileNotFoundError("fixture")

    monkeypatch.setattr(corporate.historical, "load_historical_valuation", unavailable)
    app = AppTest.from_file("app.py", default_timeout=15).run()
    assert not app.exception
    assert any("Corporate valuation unavailable" in error.value for error in app.error)
    assert metric(app, "Permitted direct Deere cap") == "0.0%"

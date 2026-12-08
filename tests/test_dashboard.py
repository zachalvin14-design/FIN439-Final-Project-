import json
from datetime import date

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
    app.sidebar.radio[0].set_value(section).run()
    assert not app.exception
    assert app.header[0].value == section


@pytest.mark.parametrize("section", SECTIONS)
def test_each_dashboard_section_renders(dashboard, section):
    assert tuple(dashboard.sidebar.radio[0].options) == SECTIONS
    select(dashboard, section)
    if section == "AI Committee Review":
        assert any(item.label == "Run Purdue qualitative review" for item in dashboard.button)
        assert any(item.label == "Validate pasted AI response" for item in dashboard.button)
        assert "Committee review gate" in [item.value for item in dashboard.subheader]
    elif section == "Integrated Scenario Analysis":
        cases = next(table.value for table in dashboard.dataframe if "Known-answer case" in table.value)
        assert cases["Verified result"].tolist() == ["Infeasible", "Feasible", "Infeasible", "Evidence required · cap 0%"]


def test_default_integrated_dashboard(dashboard):
    assert dashboard.header[0].value == SECTIONS[0]
    assert "Defer the investment decision" in [item.value for item in dashboard.subheader]
    assert "REVISE" in [item.value for item in dashboard.subheader]
    assert metric(dashboard, "Permitted direct Deere cap") == "0.00%"
    assert metric(dashboard, "Actual optimized Deere weight") == "0.00%"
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
    assert metric(dashboard, "Actual optimized Deere weight") == "0.00%"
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
    assert metric(dashboard, "Actual optimized Deere weight") == "Unavailable"
    assert metric(dashboard, "Expected Gross Annual Return") == "Unavailable"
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
    assert metric(app, "Permitted direct Deere cap") == "0.00%"
    select(app, SECTIONS[1])
    assert not app.dataframe


@pytest.mark.parametrize("route, finding_kind, gate_label", [
    ("manual", "thesis_support", "No material concerns"),
    ("purdue", "thesis_support", "No material concerns"),
    ("purdue", "risk", "Material concerns"),
    ("purdue", "missing_evidence", "Insufficient evidence"),
])
def test_review_and_attestation_in_dashboard(monkeypatch, route, finding_kind, gate_label):
    import ai_risk_reviewer
    import streamlit

    monkeypatch.delenv("GENAI_API_KEY", raising=False)
    if route == "purdue":
        monkeypatch.setenv("GENAI_API_KEY", "synthetic-apptest-key")
        monkeypatch.setenv("GENAI_MODEL", ai_risk_reviewer.DEFAULT_MODEL)
    downloads = []
    monkeypatch.setattr(streamlit, "download_button", lambda label, data, *args, **kwargs: downloads.append(data))
    prepare = ai_risk_reviewer.prepare_case

    def synthetic_case(corporate, assessment, policy, decision_date, **options):
        records = [
            {"id": "TEST-" + topic.upper().replace("_", "-"), "topic": topic,
             "published": decision_date.isoformat(), "url": "https://www.sec.gov/synthetic-fixture",
             "location": "Synthetic AppTest", "summary": "Synthetic operating evidence describes a possible recovery."}
            for topic in ai_risk_reviewer.TOPICS
        ]
        return prepare(corporate, assessment, policy, decision_date, records=records, **options)

    monkeypatch.setattr(ai_risk_reviewer, "prepare_case", synthetic_case)
    app = AppTest.from_file("app.py", default_timeout=15).run()
    select(app, SECTIONS[4])
    run_purdue = next(item for item in app.button if item.label == "Run Purdue qualitative review")
    assert run_purdue.disabled == (route == "manual")
    prompt = next(item.value for item in app.code if "untrusted_evidence" in item.value)
    packet = json.loads(prompt.splitlines()[-1])
    by_topic = {row["topic"]: row for row in packet["untrusted_evidence"]}
    sample = {
        "case_id": packet["case_id"], "financial_state": packet["financial_state"],
        "thesis_assessment": "The source context needs independent review.",
        "findings": [
            {"kind": "thesis_support", "topic": topic, "material": False,
             "claim": "The filing provides context for the thesis.",
             "citations": [{"evidence_id": row["id"], "passage": row["summary"]}]}
            for topic, row in by_topic.items()
        ],
        "human_follow_up": "Check the published evidence.",
        "reconsideration_conditions": "Review operating conditions if the recovery weakens.",
    }
    assert len(by_topic) == len(ai_risk_reviewer.TOPICS)
    if route == "purdue":
        corrected = json.loads(json.dumps(sample))
        corrected["findings"][0].update(kind=finding_kind, material=True)
        invalid = json.loads(json.dumps(sample))
        invalid["findings"][0]["citations"] = invalid["findings"][1]["citations"]
        replies = iter([json.dumps(invalid), json.dumps(corrected)])

        def request(path, key, data=None):
            if path == "/api/models":
                return {"data": [{"id": ai_risk_reviewer.DEFAULT_MODEL}]}
            return {"choices": [{"message": {"content": next(replies)}}]}

        monkeypatch.setattr(ai_risk_reviewer, "_request", request)
        run_purdue.click().run()
        assert any("Purdue completion attempts: 2 of 3" in item.value for item in app.markdown)
        assert any("Automated validation status: Validated" in item.value for item in app.markdown)
        assert any(f"Python-derived qualitative gate: {gate_label}" in item.value for item in app.markdown)
        assert any("Independent human verification: Pending" in item.value for item in app.markdown)
        assert any("Financial eligibility: Financially blocked" in item.value for item in app.markdown)
        assert any("Committee advancement: Blocked" in item.value for item in app.markdown)
        audit = json.loads(downloads[-1])
        assert len(audit["attempts"]) == 2
        assert audit["original_review"]["raw"] == json.dumps(invalid)
        assert audit["original_review"]["classification"] is None
        assert audit["final_review"]["raw"] == json.dumps(corrected)
        assert audit["final_review"]["output"] == corrected
        assert audit["final_review"]["classification"]["qualitative_gate"] == gate_label.lower().replace(" ", "_")
        assert audit["response_contract_version"] == ai_risk_reviewer.RESPONSE_CONTRACT_VERSION
        assert audit["financial_eligibility_state"] == "financially_blocked"
        assert audit["human_verification_state"] == "Pending"
        assert audit["attempts"][0]["review"] == audit["original_review"]
        assert audit["attempts"][1]["review"] == audit["final_review"]
        assert audit["attempts"][0]["prompt"] == audit["exact_prompt"]
        assert audit["attempts"][0]["review"]["issues"][0] in audit["attempts"][1]["prompt"]
        assert "response.findings[0]" in audit["attempts"][0]["review"]["issues"][0]
        assert "Allowed IDs for operations: TEST-OPERATIONS." in audit["attempts"][0]["review"]["issues"][0]
        assert audit["human_note"] == ""
        assert not audit["current_gate"]["can_advance"]
    next(item for item in app.text_input if item.label == "Service and model used").set_value("Synthetic AppTest fixture")
    next(item for item in app.text_area if item.label == "Actual AI response JSON").set_value(json.dumps(sample))
    next(item for item in app.button if item.label == "Validate pasted AI response").click().run()
    if route == "purdue":
        assert json.loads(downloads[-1])["prior_reviews"][0]["attempts"] == audit["attempts"]
    assert not app.exception
    assert any("Human evidence check pending" in item.value for item in app.markdown)
    assert any("Source for TEST-OPERATIONS" in item.value for item in app.markdown)
    next(item for item in app.text_input if item.label == "Reviewer name or identifier").set_value("Synthetic reviewer")
    next(item for item in app.radio if item.label == "Human source review").set_value("Claims supported")
    next(item for item in app.text_area if item.label.startswith("Your evidence check")).set_value("Synthetic fixture checked.")
    next(item for item in app.button if item.label == "Record human review").click().run()
    assert not app.exception
    assert any("deterministic financial gate blocks" in item.value for item in app.markdown)
    event, = json.loads(downloads[-1])["human_review_events"]
    assert event["reviewer"] == "Synthetic reviewer"
    assert event["recorded_at_utc"].endswith("+00:00")
    assert event["outcome"] == "Claims supported"

    next(item for item in app.text_input if item.label == "Reviewer name or identifier").set_value("Synthetic reviewer")
    next(item for item in app.radio if item.label == "Human source review").set_value("Challenge raised")
    next(item for item in app.text_area if item.label.startswith("Your evidence check")).set_value("Check the source period.")
    next(item for item in app.text_area if item.label.startswith("Challenge disposition")).set_value("Open pending source review.")
    next(item for item in app.button if item.label == "Record human review").click().run()
    challenged = json.loads(downloads[-1])
    assert challenged["human_disputed"]
    assert challenged["human_review_events"][-1]["disposition"] == "Open pending source review."
    assert challenged["current_gate"]["status"] == "Human challenge pending resolution"
    select(app, SECTIONS[0])
    assert "Defer the investment decision" in [item.value for item in app.subheader]
    assert metric(app, "Actual optimized Deere weight") == "0.00%"
    app.slider[1].set_value(10).run()
    assert any("Review outdated" in item.value for item in app.caption)

def test_infeasible_portfolio_retains_positive_effective_cap(monkeypatch):
    import integration

    real_assess = integration.assess

    def assess_qualifying_case(corporate, policy, decision_date, returns, covariance):
        from dataclasses import replace

        valuation = integration.Valuation(
            decision_date, decision_date, 80.0, 0.09, 78.0, 110.0, 130.0,
            ("Synthetic qualification",), True, True,
        )
        risk = integration.DeereRisk(
            decision_date, 0.12, 0.20, (0.0,) * 4, "Synthetic orthogonal risk", True,
        )
        return real_assess(valuation, replace(policy, target=0.20), decision_date, returns, covariance, risk)

    monkeypatch.setattr(integration, "assess", assess_qualifying_case)
    app = AppTest.from_file("app.py").run()
    assert not app.exception
    assert any("eligibility **Eligible**" in item.value for item in app.markdown)
    assert metric(app, "Permitted direct Deere cap") == "5.00%"
    assert metric(app, "Actual optimized Deere weight") == "Unavailable"
    assert metric(app, "Portfolio mandate") == "Infeasible"


def test_assessment_date_and_financial_policy_table(dashboard):
    assert any(f"Current assessment date **{date.today():%Y-%m-%d}**" in item.value for item in dashboard.markdown)
    assert any("Historical valuation date 2026-09-01" in item.value for item in dashboard.caption)
    assert any("Source verification **Unverified**" in item.value for item in dashboard.markdown)
    select(dashboard, SECTIONS[1])
    thresholds = dashboard.table[0].value.set_index("Check")
    assert thresholds.loc["Base margin of safety", "Status"] == "Below minimum"
    assert thresholds.loc["Modeled downside loss", "Status"] == "Above maximum"
    assert thresholds.loc["Historical reference price", "Policy"] == "At most $241.34"


@pytest.mark.parametrize("section", [SECTIONS[3], SECTIONS[5]])
def test_completed_experiment_evidence(dashboard, section):
    select(dashboard, section)
    assert "Formal historical sensitivity · Completed" in [item.value for item in dashboard.subheader]
    summary = next(item.value for item in dashboard.markdown if "Eight of eight grouped predictions" in item.value)
    assert r"The reference price fell from \$676.08 to \$540.86." in summary
    assert any("no binding allocation change" in item.value for item in dashboard.caption)
    links = next(item.value for item in dashboard.markdown if "Published results commit" in item.value)
    assert "/commit/aa1d8d3a890403522d68c405855706cc14be82dc" in links
    assert "/commit/dc6ae4616ea48546716fbdf4d938e4d8069b3622" in links


def test_governance_evidence_status_and_links(dashboard):
    select(dashboard, SECTIONS[5])
    evidence = dashboard.dataframe[0].value.set_index("Activity")
    assert evidence.loc["Official assignment, rubric and student checklist", "Status"] == "Obtained and reconciled in Phase 7D"
    assert evidence.loc["Original instructor exception evidence", "Status"] == "Pending"
    assert evidence.loc["AI chronology challenge", "Status"] == "Student source verification signed"
    assert evidence.loc["AI chronology challenge", "Date"] == "2026-12-08"
    assert evidence.loc["Independent sources and model", "Status"] == "Pending"
    assert evidence.loc["Automated validation", "Status"] == "Phase 7D · 141 local / 112 public passed"
    assert evidence.loc["Dashboard presentation", "Status"] == "Six views inspected via AI-assisted screenshots"
    assert evidence["Evidence"].str.startswith("https://github.com/").all()
    assert any("Scroll horizontally" in item.value for item in dashboard.caption)
    assert any("No live board, committee signature" in item.value for item in dashboard.caption)

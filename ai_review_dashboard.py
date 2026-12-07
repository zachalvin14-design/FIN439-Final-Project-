"""Streamlit presentation and session-bound evidence attestation."""
import os
from dataclasses import asdict

import streamlit as st

from ai_risk_reviewer import (
    DEFAULT_MODEL, MODEL_FORMATS, build_prompt, evaluate_committee_gate, invoke_purdue,
    stable_json, validate_response,
)


def current_review_gate(case):
    record = st.session_state.get("qualitative_review")
    return evaluate_committee_gate(
        case, record["review"] if record else None,
        record["human_note"] if record else "",
        human_disputed=record["human_disputed"] if record else False,
    )


def investment_action(assessment, committee_review):
    """Only the positive financial candidate path requires a qualitative decision."""
    if assessment.investment_action != "Initiate a direct Deere position":
        return assessment.investment_action
    if committee_review.can_advance:
        return "Advance the Deere proposal for committee consideration"
    return "Defer advancement pending qualitative review"


def _store_review(case, review):
    st.session_state["qualitative_review"] = {
        "review": review, "prompt": build_prompt(case), "submitted_case": asdict(case),
        "human_note": "", "human_disputed": False,
    }


def render_ai_review(case):
    st.header("AI Committee Review")
    st.caption("Qualitative evidence review · human verification required")
    configured_model = os.getenv("GENAI_MODEL", DEFAULT_MODEL).strip()
    configured = bool(os.getenv("GENAI_API_KEY", "").strip()) and configured_model in MODEL_FORMATS
    if configured:
        st.caption(f"Purdue configuration present · {configured_model} · account access checked when requested")
    else:
        st.info("Purdue API access is not configured for this session. The manual review workflow is available.")
    st.caption(f"Evidence version · {case.evidence_version[:12]} · Case · {case.case_id[:12]}")
    st.write(
        "The reviewer interprets operating and financing risks, tests the recovery thesis against company disclosures, "
        "and identifies unsupported assumptions. This review cannot change financial inputs, mandate constraints, or position size."
    )
    with st.expander("Evidence and deterministic inputs", expanded=True):
        for item in case.evidence:
            st.markdown(f"**{item.id} · {item.published} · {item.location}**")
            st.text(item.summary)
            st.markdown(f"[Source filing]({item.url})")
        for issue in case.issues:
            st.warning(issue)
        st.json(case.financial_snapshot, expanded=False)

    if st.button("Run Purdue qualitative review", disabled=not configured or bool(case.issues), type="primary"):
        with st.spinner("Checking Purdue model access and reviewing evidence…"):
            _store_review(case, invoke_purdue(case))

    with st.expander("Manual fallback"):
        st.write("Copy the exact prompt into Purdue GenAI Studio or another course-approved service. "
                 "Paste the actual JSON answer here. The same local validator applies.")
        st.code(build_prompt(case), language="text")
        with st.form("manual_ai_review", clear_on_submit=True):
            manual_model = st.text_input("Service and model used", max_chars=100)
            raw = st.text_area("Actual AI response JSON", max_chars=30_000)
            if st.form_submit_button("Validate pasted AI response", disabled=bool(case.issues)):
                if not manual_model.strip():
                    st.error("Record the service and model used.")
                else:
                    secret = os.getenv("GENAI_API_KEY", "").strip()
                    label = manual_model.strip()
                    if secret and secret in label:
                        label = "Credential-like metadata withheld"
                    _store_review(case, validate_response(raw, case, source="Manual AI response", model=label))

    record = st.session_state.get("qualitative_review")
    if record:
        review = record["review"]
        st.subheader("Review results")
        st.caption(f"{review.source} · {review.model} · received {review.timestamp}")
        st.write(f"Automated validation status: {review.status.replace('_', ' ')}")
        for issue in review.issues:
            st.warning(issue)
        if review.output:
            output = review.output
            st.text(output["thesis_assessment"])
            for finding in output["findings"]:
                material = " · material" if finding["material"] else ""
                st.write(f"**{finding['kind'].replace('_', ' ').title()} · {finding['topic'].replace('_', ' ')}{material}**")
                st.text(finding["claim"])
                for citation in finding["citations"]:
                    st.text(f"{citation['evidence_id']} · {citation['passage']}")
            st.write("**Human follow-up**")
            st.text(output["human_follow_up"])
            st.write("**Conditions for reconsideration**")
            st.text(output["reconsideration_conditions"])
        if review.raw:
            with st.expander("Original AI response"):
                st.code(review.raw, language="json")
        if review.case_id == case.case_id and review.raw:
            with st.form(f"evidence_check_{review.timestamp}", clear_on_submit=True):
                note = st.text_area("Your evidence check or independent challenge", max_chars=3000)
                outcome = st.radio("Human source review", ["Pending", "Claims supported", "Challenge raised"])
                if st.form_submit_button("Record human review"):
                    secret = os.getenv("GENAI_API_KEY", "").strip()
                    if outcome == "Pending" or not note.strip() or (secret and secret in note):
                        st.error("Select an outcome and explain your source check without including credentials.")
                    elif outcome == "Claims supported" and review.output is None:
                        st.error("Resolve the automated validation errors before confirming claim support.")
                    else:
                        record["human_note"] = note.strip()
                        record["human_disputed"] = outcome == "Challenge raised"
            if record["human_note"]:
                st.caption("Recorded analyst challenge" if record["human_disputed"] else "Recorded human evidence check")
                st.text(record["human_note"])
        result = current_review_gate(case)
        st.download_button(
            "Download review audit record",
            stable_json({"submitted_case": record["submitted_case"], "exact_prompt": record["prompt"],
                         "original_review": asdict(review), "human_note": record["human_note"],
                         "human_disputed": record["human_disputed"], "current_gate": asdict(result)}),
            "meridian-ai-review.json", "application/json", on_click="ignore",
        )
    else:
        result = current_review_gate(case)
    st.subheader("Committee review gate")
    st.write(f"**{result.status}** · {result.reason}")
    st.caption("An evidence ID and a matching passage establish traceability. The analyst checks whether the source supports the claim in context.")

"""Streamlit presentation and session-bound evidence attestation."""
import os
from dataclasses import asdict
from datetime import datetime, timezone

import streamlit as st

from ai_risk_reviewer import (
    DEFAULT_MODEL, MAX_COMPLETION_ATTEMPTS, MODEL_FORMATS, REQUEST_TIMEOUT_SECONDS,
    RESPONSE_CONTRACT_VERSION, build_prompt, evaluate_committee_gate, invoke_purdue,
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
    previous = st.session_state.get("qualitative_review")
    if previous:
        history = st.session_state.setdefault("qualitative_review_history", [])
        history.append(_audit_record(previous, previous["gate"]))
    st.session_state["qualitative_review"] = {
        "review": review, "prompt": review.attempts[0].prompt if review.attempts else build_prompt(case),
        "submitted_case": asdict(case),
        "human_note": "", "human_disputed": False, "human_review_events": [],
    }


def _human_verification(record):
    if record is None or not record["human_note"]:
        return "Pending"
    return "Challenge raised" if record["human_disputed"] else "Claims supported"


def _audit_record(record, gate):
    final_review = asdict(record["review"])
    attempts = final_review.pop("attempts")
    for attempt in attempts:
        attempt["review"].pop("attempts")
    return {
        "submitted_case": record["submitted_case"], "exact_prompt": record["prompt"],
        "response_contract_version": final_review["response_contract_version"],
        "financial_eligibility_state": record["submitted_case"]["financial_state"],
        "human_verification_state": _human_verification(record),
        "original_review": attempts[0]["review"] if attempts else final_review,
        "final_review": final_review, "attempts": attempts, "human_note": record["human_note"],
        "human_disputed": record["human_disputed"], "current_gate": asdict(gate),
        "human_review_events": record.get("human_review_events", []),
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
    st.caption(
        f"Purdue runs one model-access check and up to {MAX_COMPLETION_ATTEMPTS} completion requests "
        f"(one initial request and up to two corrections). Network timeout: {REQUEST_TIMEOUT_SECONDS} seconds per request."
    )
    with st.expander("December 8, 2026 · archived review chronology"):
        st.markdown(
            "- **17:13 and 17:27 UTC** · Rejected for citation validation.\n"
            "- **17:38–17:39 UTC** · Rejected initial response and two corrections.\n"
            "- **17:49–17:50 UTC** · Quantitative-claim rejection followed by a validated correction. "
            "Python derived Material concerns.\n"
            "- **Historical challenge** · The archive records blocked advancement and has no separate challenge timestamp.\n"
            "- **Student follow-up** · Zachary Alvin verified the sources and signed the correction on December 8, 2026. "
            "The archived gate remains blocked. Independent financial verification remains open."
        )
        st.markdown("[Archived Phase 4 review evidence](https://github.com/zachalvin14-design/"
                    "FIN439-Final-Project-/blob/65a84f50e862f82bd8c99e4ec9498073901d94ec/evidence/ai_reviews/README.md) · "
                    "[Signed chronology worksheet](https://github.com/zachalvin14-design/"
                    "FIN439-Final-Project-/blob/main/docs/ai-challenge-review-worksheet.md)")
    st.caption(f"Assessment date · {case.financial_snapshot['decision_date']}")
    st.caption(f"Evidence version · {case.evidence_version[:12]} · Case · {case.case_id[:12]}")
    financial_status = {
        "eligible_candidate": "Eligible financial candidate",
        "financially_blocked": "Financially blocked",
    }[case.financial_state]
    st.write(f"Financial eligibility: {financial_status}")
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
        with st.spinner("Checking Purdue model access, reviewing evidence, and correcting invalid output if needed…"):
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
        st.subheader("AI-generated qualitative analysis")
        submitted = record["submitted_case"]
        st.caption(f"Reviewed case date · {submitted['financial_snapshot']['decision_date']} "
                   f"· Evidence version · {submitted['evidence_version'][:12]}")
        st.caption(f"{review.source} · {review.model} · received {review.timestamp} "
                   f"· response contract v{review.response_contract_version}")
        st.write(f"Automated validation status: {review.status.replace('_', ' ')}")
        if review.source == "Purdue GenAI Studio API":
            st.write(f"Purdue completion attempts: {len(review.attempts)} of {MAX_COMPLETION_ATTEMPTS}")
        for issue in review.issues:
            st.text(issue)
        if review.classification:
            classification = review.classification
            st.write(f"Python-derived review status: {classification.review_status.replace('_', ' ').capitalize()}")
            st.write(f"Python-derived qualitative gate: {classification.qualitative_gate.replace('_', ' ').capitalize()}")
            st.write(classification.reason)
        else:
            st.write("Python-derived qualitative gate: Not available")
        if review.output:
            output = review.output
            sources = {item["id"]: item for item in submitted["evidence"]}
            st.text(output["thesis_assessment"])
            for finding in output["findings"]:
                material = " · material" if finding["material"] else ""
                st.write(f"**{finding['kind'].replace('_', ' ').title()} · {finding['topic'].replace('_', ' ')}{material}**")
                st.text(finding["claim"])
                for citation in finding["citations"]:
                    st.text(f"{citation['evidence_id']} · {citation['passage']}")
                    source = sources[citation["evidence_id"]]
                    st.markdown(f"[Source for {source['id']} · {source['published']}]({source['url']})")
            st.write("**Human follow-up**")
            st.text(output["human_follow_up"])
            st.write("**Conditions for reconsideration**")
            st.text(output["reconsideration_conditions"])
        if review.attempts:
            with st.expander("Purdue attempt history"):
                for index, attempt in enumerate(review.attempts, start=1):
                    result = attempt.review
                    stage = "Initial" if index == 1 else "Correction"
                    st.text(f"Attempt {index} · {stage} · {result.model} · {result.timestamp} · {result.status}"
                            f" · contract v{result.response_contract_version}")
                    for issue in result.issues:
                        st.text(issue)
                    if result.raw:
                        st.code(result.raw, language="json")
        elif review.raw:
            with st.expander("Original AI response"):
                st.code(review.raw, language="json")
        if (review.case_id == case.case_id and review.response_contract_version == RESPONSE_CONTRACT_VERSION
                and review.raw):
            with st.form(f"evidence_check_{review.timestamp}", clear_on_submit=True):
                reviewer = st.text_input("Reviewer name or identifier", max_chars=120)
                disposition = st.text_area(
                    "Challenge disposition or next action", max_chars=1000,
                    help="Required when raising or closing a challenge. Cite the evidence or identify the outstanding check.",
                )
                note = st.text_area("Your evidence check or independent challenge", max_chars=3000)
                outcome = st.radio("Human source review", ["Pending", "Claims supported", "Challenge raised"])
                if st.form_submit_button("Record human review"):
                    secret = os.getenv("GENAI_API_KEY", "").strip()
                    if (outcome == "Pending" or not reviewer.strip() or not note.strip()
                            or (secret and any(secret in value for value in (reviewer, note, disposition)))):
                        st.error("Enter a reviewer identifier, select an outcome, and explain the source check without credentials.")
                    elif (outcome == "Challenge raised" or record["human_disputed"]) and not disposition.strip():
                        st.error("Record the challenge disposition or next action.")
                    elif outcome == "Claims supported" and review.status != "Validated":
                        st.error("Resolve the automated validation errors before confirming claim support.")
                    else:
                        record["human_note"] = note.strip()
                        record["human_disputed"] = outcome == "Challenge raised"
                        record.setdefault("human_review_events", []).append({
                            "reviewer": reviewer.strip(), "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
                            "outcome": outcome, "source_check": note.strip(), "disposition": disposition.strip(),
                        })
            if record["human_note"]:
                st.caption("Recorded analyst challenge" if record["human_disputed"] else "Recorded human evidence check")
                st.text(record["human_note"])
        if record.get("human_review_events"):
            with st.expander("Human review timeline"):
                for event in record["human_review_events"]:
                    st.text(f"{event['recorded_at_utc']} · {event['reviewer']} · {event['outcome']}")
                    st.text(event["source_check"])
                    if event["disposition"]:
                        st.text(event["disposition"])
        result = current_review_gate(case)
        record["gate"] = result
        audit = _audit_record(record, result)
        audit["prior_reviews"] = st.session_state.get("qualitative_review_history", [])
        st.download_button(
            "Download review audit record",
            stable_json(audit),
            "meridian-ai-review.json", "application/json", on_click="ignore",
        )
    else:
        result = current_review_gate(case)
    source_review = _human_verification(record)
    if record and record["review"].case_id != case.case_id:
        source_review = "Pending for the current case"
    st.write(f"Independent human verification: {source_review}")
    st.subheader("Committee review gate")
    st.write(f"**{result.status}** · {result.reason}")
    st.write("Committee advancement: " + ("Eligible for human committee consideration" if result.can_advance else "Blocked"))
    st.caption("A matching passage establishes citation traceability. Independent source verification checks factual accuracy, chronology and whether the source supports the claim.")

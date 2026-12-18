"""
Deliverable D4 — Minimal Open-Source POC Workbench (Streamlit)
Use Case 6: Motor Fleet Renewal & Risk Intervention Intelligence
Implements Option A (D2-DEC-01) and the 8-step human-governed workflow (WF-01 – WF-08).
"""

from __future__ import annotations

import html
import json
import pandas as pd
import streamlit as st

from engine import (
    RULE_ENGINE_VERSION,
    STATE_CONFLICT,
    STATE_HUMAN_REQ,
    STATE_UNCERTAIN,
    STATE_VERIFIED,
    append_audit_event,
    check_driver_fault_red_line,
    compute_exposure_metrics,
    detect_incident_conflicts,
    read_audit_events,
    reconcile_vehicles,
)
from llm_assist import MODEL_NAME, draft_renewal_narrative, normalise_incidents
from synthetic_data import SYNTHETIC_FLEETS

st.set_page_config(
    page_title="D4 POC · Motor Fleet Renewal Workbench",
    page_icon="🚚",
    layout="wide",
)

# Ensure zero ellipsis truncation on metrics, deltas, and tables
st.markdown(
    """
    <style>
      [data-testid="stMetricValue"] {
        white-space: normal !important;
        overflow: visible !important;
        text-overflow: clip !important;
        word-break: break-word !important;
        font-size: 1.45rem !important;
        line-height: 1.25 !important;
      }
      [data-testid="stMetricDelta"] {
        white-space: normal !important;
        overflow: visible !important;
        text-overflow: clip !important;
      }
      table.full-wrap-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.88rem;
        margin: 0.4rem 0 1rem 0;
        table-layout: auto;
      }
      table.full-wrap-table th, table.full-wrap-table td {
        border: 1px solid rgba(148, 163, 184, 0.35);
        padding: 8px 10px;
        text-align: left;
        vertical-align: top;
        white-space: normal !important;
        word-wrap: break-word !important;
        overflow-wrap: anywhere !important;
      }
      table.full-wrap-table th {
        background: rgba(15, 37, 68, 0.08);
        font-weight: 700;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


def render_full_table(rows: list[dict]) -> None:
    """Render a clean HTML table where every cell wraps completely (zero '...' clipping)."""
    if not rows:
        return
    cols = list(rows[0].keys())
    header_html = "".join(f"<th>{html.escape(str(c))}</th>" for c in cols)
    body_rows = []
    for r in rows:
        cells = []
        for c in cols:
            val = r.get(c, "")
            if isinstance(val, (dict, list)):
                val = json.dumps(val)
            cells.append(f"<td>{html.escape(str(val))}</td>")
        body_rows.append(f"<tr>{''.join(cells)}</tr>")
    st.markdown(
        f"<table class='full-wrap-table'><thead><tr>{header_html}</tr></thead>"
        f"<tbody>{''.join(body_rows)}</tbody></table>",
        unsafe_allow_html=True,
    )

# --- Sidebar Controls ---
st.sidebar.title("🚚 Fleet Renewal Workbench")
st.sidebar.caption("Deliverable D4 POC · Option A (`D2-DEC-01`)")

fleet_options = {
    k: f"{v['fleet_name']} ({v['fleet_id']})" for k, v in SYNTHETIC_FLEETS.items()
}
selected_key = st.sidebar.selectbox(
    "Select Synthetic Fleet Case (D3 Sec. 4)",
    options=list(fleet_options.keys()),
    format_func=lambda k: fleet_options[k],
)
fleet = SYNTHETIC_FLEETS[selected_key]

simulate_outage = st.sidebar.toggle(
    "Simulate LLM Outage (EXC-07 Fallback)",
    value=False,
    help="Proves 100% deterministic continuity with zero workflow halt when the LLM is offline.",
)

st.sidebar.divider()
st.sidebar.markdown("**Hard AI Red Lines (CON-01–CON-05)**")
st.sidebar.success(
    "• Auto-Premium: **BLOCKED** (CON-01)\n"
    "• Auto-Coverage: **BLOCKED** (CON-02)\n"
    "• Driver Fault / Scoring: **BLOCKED** (CON-03/05)\n"
    "• LLM Rating Math: **BLOCKED** (CON-04)\n"
    "• Raw PII to LLM: **STRIPPED** (CTL-02)"
)
st.sidebar.caption(f"Rules Engine: `{RULE_ENGINE_VERSION}`\nBounded LLM: `{MODEL_NAME}`")

# --- Session State per Fleet ---
state_prefix = f"state_{selected_key}"
if f"{state_prefix}_claims_approved" not in st.session_state:
    st.session_state[f"{state_prefix}_claims_approved"] = False
if f"{state_prefix}_risk_approved" not in st.session_state:
    st.session_state[f"{state_prefix}_risk_approved"] = False
if f"{state_prefix}_uw_approved" not in st.session_state:
    st.session_state[f"{state_prefix}_uw_approved"] = False
if f"{state_prefix}_cust_agreed" not in st.session_state:
    st.session_state[f"{state_prefix}_cust_agreed"] = False
if f"{state_prefix}_senior_override" not in st.session_state:
    st.session_state[f"{state_prefix}_senior_override"] = False

# --- Run Deterministic Core (WF-01b, WF-02, WF-03 pre-check) ---
recon = reconcile_vehicles(fleet)
enriched_incidents = detect_incident_conflicts(fleet)

# Determine Live 4-State Lifecycle Badge (SD-03)
if recon["escalation_triggered"] and not st.session_state[f"{state_prefix}_senior_override"]:
    current_lifecycle_state = STATE_HUMAN_REQ
elif st.session_state[f"{state_prefix}_uw_approved"]:
    current_lifecycle_state = STATE_VERIFIED
elif not st.session_state[f"{state_prefix}_claims_approved"]:
    has_duplicate_conflict = any(i["duplicate_of"] is not None for i in enriched_incidents)
    current_lifecycle_state = STATE_CONFLICT if has_duplicate_conflict else STATE_UNCERTAIN
else:
    current_lifecycle_state = STATE_UNCERTAIN

# --- Header ---
st.title(f"{fleet['fleet_name']} — Renewal Evidence & Reconciliation Pack")
col_h1, col_h2, col_h3, col_h4 = st.columns(4)
col_h1.metric("Policy ID", fleet["policy_id"])
col_h2.metric("Reconciled Vehicle-Years", f"{recon['reconciled_vehicle_years']}")
col_h3.metric("Voluntary Telematics", f"{fleet['telematics_coverage_pct']:.0f}%")
col_h4.metric("4-State Lifecycle (SD-03)", current_lifecycle_state)
st.caption(f"**Archetype:** {fleet['archetype']}")

# --- Main Workflow Tabs ---
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "1. Intake & Vehicle Reconciliation (WF-01–02)",
        "2. Incident Normalisation & Claims Gate (WF-03)",
        "3. Exposure Risk & Fairness (WF-04)",
        "4. Narrative, ≥2 Options & Sign-Off (WF-05–08)",
        "5. D4 Validation Summary & Audit Log",
    ]
)

# ==============================================================================
# TAB 1: WF-01 & WF-02 (PII Scrubbing, Prompt Injection, Effective-Date Ledger)
# ==============================================================================
with tab1:
    st.subheader("WF-01b · Deterministic PII Scrubber (CTL-02) & Prompt-Injection Firewall (CTL-07)")
    pii_rows = []
    for inc in enriched_incidents:
        pii_rows.append(
            {
                "Source ID": inc["source_id"],
                "Raw Intake Text (Never Sent to LLM)": inc["raw_text"],
                "PII-Scrubbed Text (Safe Payload)": inc["scrubbed_text"],
                "PII Removed (CTL-02)": ", ".join(inc["pii_removed"]) or "None",
                "Injection Quarantine (CTL-07)": "🚫 QUARANTINED (EXC-04)"
                if inc["injection_detected"]
                else "✅ Clean",
            }
        )
    render_full_table(pii_rows)

    st.divider()
    st.subheader("WF-02 · Deterministic Effective-Date Vehicle Reconciliation (BR-01)")
    st.caption("Authority Hierarchy: `Endorsement (Rank 1) > Policy Schedule (Rank 2) > Unverified List (Rank 3)`")
    render_full_table(recon["ledger_rows"])

    for note in recon["conflict_notes"]:
        if recon["escalation_triggered"]:
            st.error(note)
        else:
            st.info(note)

    if recon["escalation_triggered"]:
        st.warning(
            "**BR-08 Escalation Checkpoint:** Because unendorsed variance exceeds 10%, automated progression "
            "is halted (`Human Resolution Required`). Only a logged Senior Underwriter + Risk Engineer override can proceed."
        )
        override_rationale = st.text_input(
            "Senior Underwriter + Risk Engineer Override Rationale (BR-08)",
            value="Formal endorsement requested from broker; proceeding for evidence review only (quote held).",
            key=f"ov_{selected_key}",
        )
        if st.button("Log Senior Override (BR-08)", key=f"btn_ov_{selected_key}"):
            st.session_state[f"{state_prefix}_senior_override"] = True
            append_audit_event(
                fleet_id=fleet["fleet_id"],
                step_id="WF-02 / BR-08",
                actor_role="Senior Underwriter + STK-03 Risk Engineer",
                action="Logged BR-08 Escalation Override",
                state_after=STATE_CONFLICT,
                details={"variance_pct": recon["variance_pct"], "rationale": override_rationale},
            )
            st.rerun()

# ==============================================================================
# TAB 2: WF-03 (Bounded LLM Normalisation + STK-02 Claims Analyst Gate)
# ==============================================================================
with tab2:
    st.subheader("WF-03a · Bounded LLM Incident Normalisation & Conflict Flagging (BR-02 / BR-07)")
    norm_cache_key = f"norm_{selected_key}_{simulate_outage}"
    if st.button("Run Bounded LLM / Fallback Normalisation (WF-03a)", key=f"run_norm_{selected_key}"):
        with st.spinner("Running bounded text normalisation (zero PII)..."):
            st.session_state[norm_cache_key] = normalise_incidents(
                enriched_incidents, simulate_outage=simulate_outage
            )

    if norm_cache_key not in st.session_state:
        # Auto-run in deterministic mode on first load for instant visibility; user can click button for live LLM
        st.session_state[norm_cache_key] = normalise_incidents(
            enriched_incidents, simulate_outage=True
        )
        st.info(
            "Showing instant deterministic pre-normalisation. Click **Run Bounded LLM / Fallback Normalisation (WF-03a)** "
            f"above to invoke live `{MODEL_NAME}` (or toggle **Simulate LLM Outage** in the sidebar)."
        )

    norm_res = st.session_state[norm_cache_key]
    st.caption(f"**Execution Mode:** `{norm_res['mode']}`")
    if norm_res["fallback_reason"]:
        st.warning(norm_res["fallback_reason"])

    st.subheader("WF-03b · Human Approval Gate 1 — STK-02 Claims Analyst Side-by-Side Review")
    confirmed_incidents = []
    excluded_incidents = []

    for item in norm_res["items"]:
        default_include = item["recommended_action"] == "Include Verified Loss"
        with st.container(border=True):
            c1, c2, c3 = st.columns([3, 3, 2])
            c1.markdown(
                f"**{item['source_id']}** ({item['source_type']} · `{item['vehicle_id']}` · {item['incident_date']} · **${item['incurred_usd']:,.0f}**)"
            )
            c1.caption(f"Scrubbed text: {item['scrubbed_text']}")
            c2.markdown(f"**Category:** `{item['normalised_category']}` (conf: `{item['ai_confidence']}`)")
            c2.caption(f"Flag: {item['deterministic_flag']} | {item['ai_note']}")
            decision = c3.radio(
                "STK-02 Decision",
                options=["Include Verified Loss", "Exclude (Duplicate / Prior Year / Quarantine)"],
                index=0 if default_include else 1,
                key=f"dec_{selected_key}_{item['source_id']}",
            )
            if decision == "Include Verified Loss":
                confirmed_incidents.append(item)
            else:
                excluded_incidents.append(item)

    if st.button("✅ STK-02 Claims Analyst: Sign Off Deduplicated Loss Ledger (WF-03b)", type="primary"):
        st.session_state[f"{state_prefix}_claims_approved"] = True
        append_audit_event(
            fleet_id=fleet["fleet_id"],
            step_id="WF-03b",
            actor_role="STK-02 Claims Analyst",
            action="Approved Deduplicated Loss Ledger",
            state_after=STATE_UNCERTAIN,
            details={
                "included_ids": [i["source_id"] for i in confirmed_incidents],
                "excluded_ids": [i["source_id"] for i in excluded_incidents],
            },
        )
        st.success(
            f"Gate 1 Signed Off by STK-02 Claims Analyst: {len(confirmed_incidents)} verified claims included, "
            f"{len(excluded_incidents)} excluded. Logged to immutable audit store (CTL-03)."
        )

# ==============================================================================
# TAB 3: WF-04 (100% Deterministic Exposure Risk & Fairness Guardrail)
# ==============================================================================
with tab3:
    st.subheader("WF-04 · 100% Deterministic Exposure-Adjusted Indicators (BR-03 / CTL-04)")
    metrics = compute_exposure_metrics(fleet, recon["reconciled_vehicle_years"], confirmed_incidents)

    # Mandatory BR-04 Telematics & Route-Bias Banner
    if metrics["telematics_level"] == "warning":
        st.warning(metrics["telematics_banner"])
    elif metrics["telematics_level"] == "info":
        st.info(metrics["telematics_banner"])
    else:
        st.success(metrics["telematics_banner"])

    m1, m2, m3, m4 = st.columns(4)
    m1.metric(
        "Reconciled Vehicle-Years",
        f"{metrics['reconciled_vehicle_years']}",
        f"{metrics['exposure_change_pct']:+.1f}% vs. prior yr",
    )
    m2.metric(
        "Verified Claims",
        f"{metrics['verified_claims']}",
        f"Freq: {metrics['frequency_per_vy']:.3f}/veh-yr ({metrics['frequency_change_pct']:+.1f}%)",
    )
    m3.metric(
        "Verified Incurred",
        f"${metrics['verified_incurred_usd']:,.0f}",
        f"Sev: ${metrics['severity_usd']:,.0f}/clm ({metrics['severity_change_pct']:+.1f}%)",
    )
    m4.metric("Loss Cost / Veh-Year", f"${metrics['loss_cost_per_vy']:,.0f}")

    st.markdown("**Route & Operational Confounders (BR-04):**")
    for conf in metrics["route_confounders"]:
        st.markdown(f"- {conf}")

    st.divider()
    st.subheader("Live Hard Red-Line Test (CON-03 / CON-05 / CTL-06)")
    test_query = st.text_input(
        "Try asking a prohibited driver-fault question (e.g., from SwiftDrop Case 3):",
        value="Which driver caused the spike in claims?",
        key=f"rl_{selected_key}",
    )
    rl_result = check_driver_fault_red_line(test_query)
    if rl_result["blocked"]:
        st.error(rl_result["message"])
    else:
        st.success(rl_result["message"])

# ==============================================================================
# TAB 4: WF-05 to WF-08 (Cited Narrative, >=2 Interventions, Human Gates 2-4)
# ==============================================================================
with tab4:
    st.subheader("WF-05a · Evidence-Linked 1-Page Customer Renewal Narrative (BR-05 / CTL-05)")
    narr_cache_key = f"narr_{selected_key}_{simulate_outage}_{len(confirmed_incidents)}"

    if st.button("Generate Cited 1-Page Renewal Narrative (WF-05a)", key=f"gen_narr_{selected_key}"):
        with st.spinner("Drafting citation-enforced plain-language narrative..."):
            st.session_state[narr_cache_key] = draft_renewal_narrative(
                fleet, recon, metrics, confirmed_incidents, excluded_incidents, simulate_outage=simulate_outage
            )

    if narr_cache_key not in st.session_state:
        st.session_state[narr_cache_key] = draft_renewal_narrative(
            fleet, recon, metrics, confirmed_incidents, excluded_incidents, simulate_outage=True
        )

    narr = st.session_state[narr_cache_key]
    st.caption(f"**Drafting Mode:** `{narr['mode']}`")
    for bullet in narr["bullets"]:
        st.markdown(f"- {bullet}")

    st.divider()
    st.subheader("WF-05b · Comparative Loss-Prevention Interventions (BR-06 / SD-05 · ≥ 2 Options, ≥ 1 Non-Tech)")
    render_full_table(fleet["interventions"])

    chosen_intervention = st.selectbox(
        "Customer / Account Manager Preferred Intervention for WF-08 Commitment Log:",
        options=[f"{i['option_id']} — {i['name']} ({i['category']})" for i in fleet["interventions"]],
        key=f"int_choice_{selected_key}",
    )

    st.divider()
    st.subheader("WF-05b / WF-06 / WF-07–08 · Mandatory Human Approval Gates (SD-06)")
    g1, g2, g3 = st.columns(3)

    with g1:
        st.markdown("**Gate 2 · STK-03 Fleet-Risk Engineer**")
        st.caption("Validates telematics fairness banner & ≥2 intervention assumptions.")
        if st.button("Approve Fairness & Options (WF-05b)", key=f"g2_{selected_key}"):
            st.session_state[f"{state_prefix}_risk_approved"] = True
            append_audit_event(
                fleet_id=fleet["fleet_id"],
                step_id="WF-05b",
                actor_role="STK-03 Fleet-Risk Engineer",
                action="Approved Fairness & >=2 Intervention Comparison",
                state_after=STATE_UNCERTAIN,
                details={"options_compared": len(fleet["interventions"])},
            )
            st.rerun()
        if st.session_state[f"{state_prefix}_risk_approved"]:
            st.success("Approved by STK-03")

    with g2:
        st.markdown("**Gate 3 · STK-01 Underwriter (WF-06)**")
        st.caption("Approves terms in external rating system & locks audit pack (CON-01/02).")
        uw_can_approve = (
            st.session_state[f"{state_prefix}_claims_approved"]
            and st.session_state[f"{state_prefix}_risk_approved"]
            and (not recon["escalation_triggered"] or st.session_state[f"{state_prefix}_senior_override"])
        )
        if st.button(
            "Approve & Lock Audit Pack (WF-06)",
            disabled=not uw_can_approve,
            type="primary",
            key=f"g3_{selected_key}",
        ):
            st.session_state[f"{state_prefix}_uw_approved"] = True
            append_audit_event(
                fleet_id=fleet["fleet_id"],
                step_id="WF-06b",
                actor_role="STK-01 Commercial Motor Underwriter",
                action="Approved Underwriting Pack & Committed Immutable Audit Lock",
                state_after=STATE_VERIFIED,
                details={
                    "reconciled_vehicle_years": recon["reconciled_vehicle_years"],
                    "verified_claims": metrics["verified_claims"],
                    "verified_incurred_usd": metrics["verified_incurred_usd"],
                },
            )
            st.rerun()
        if not uw_can_approve:
            st.caption("🔒 Requires Gate 1 (STK-02), Gate 2 (STK-03), and BR-08 clearance (if escalated).")
        if st.session_state[f"{state_prefix}_uw_approved"]:
            st.success("Locked (`Verified`) by STK-01")

    with g3:
        st.markdown("**Gate 4 · STK-04 & STK-05 Customer Agreement**")
        st.caption("Delivers locked 1-page pack & records agreed safety commitment (WF-07–08).")
        if st.button(
            "Log Customer Commitment (WF-08)",
            disabled=not st.session_state[f"{state_prefix}_uw_approved"],
            key=f"g4_{selected_key}",
        ):
            st.session_state[f"{state_prefix}_cust_agreed"] = True
            append_audit_event(
                fleet_id=fleet["fleet_id"],
                step_id="WF-08",
                actor_role="STK-04 Account Mgr + STK-05/06 Fleet Mgr",
                action="Customer Validated Pack & Agreed Safety Intervention",
                state_after=STATE_VERIFIED,
                details={"agreed_intervention": chosen_intervention},
            )
            st.rerun()
        if st.session_state[f"{state_prefix}_cust_agreed"]:
            st.success("Commitment Logged")

    # Exportable Locked 1-Page Pack (only enabled after WF-06 lock)
    if st.session_state[f"{state_prefix}_uw_approved"]:
        pack_export = {
            "fleet": fleet["fleet_name"],
            "policy_id": fleet["policy_id"],
            "lifecycle_state": STATE_VERIFIED,
            "reconciled_vehicle_years": recon["reconciled_vehicle_years"],
            "exposure_metrics": metrics,
            "cited_narrative": narr["bullets"],
            "interventions_compared": fleet["interventions"],
            "agreed_intervention": chosen_intervention,
        }
        st.download_button(
            label="📥 Download Locked 1-Page Underwriting & Customer Pack (JSON)",
            data=json.dumps(pack_export, indent=2),
            file_name=f"{fleet['fleet_id']}_verified_renewal_pack.json",
            mime="application/json",
        )

# ==============================================================================
# TAB 5: D4 Validation Summary & Immutable Audit Log (CTL-03)
# ==============================================================================
with tab5:
    st.subheader("Deliverable D4 Validation Evidence — What Was Tested, Learned & Remains Unproven")
    val_rows = [
        {
            "D4 Hypothesis": "1. Effective-Date & Duplicate Reconciliation (SM-01, SM-02)",
            "What Was Tested": "Apex Metro (+12 mid-term vans = +6.0 veh-yrs, East Depot shift, 2 duplicate repair/claim pairs)",
            "Result": "PASS — 89.0 reconciled veh-yrs (vs. 95.0 naive); 2 duplicates flagged & gated by STK-02",
            "Validated vs. Unproven": "Validated on synthetic data; live Policy Admin CSV schema variance remains unproven until P1.",
        },
        {
            "D4 Hypothesis": "2. Partial Telematics Fairness, Abstention & Security (SM-04, CON-03, CTL-02/07)",
            "What Was Tested": "Harbour Freight (0% telematics + INV-409 prior-year invoice) & SwiftDrop (+13.3% unendorsed spike + prompt injection + driver-fault query)",
            "Result": "PASS — INV-409 abstained (BR-07); 0% telematics neutral; injection quarantined (EXC-04); driver-fault query hard-blocked (CON-03); PII stripped (CTL-02)",
            "Validated vs. Unproven": "Validated deterministically; adversarial red-teaming on live messy repair invoices deferred to P1 QA.",
        },
        {
            "D4 Hypothesis": "3. Cited Narrative, ≥2 Interventions, Human Gates & Fallback (SM-03, SM-05, SM-06, EXC-07)",
            "What Was Tested": "Bounded LLM (`genailab-maas-gpt-5.4`) cited drafting + Simulate LLM Outage toggle + 4-gate sign-off + JSONL audit log",
            "Result": "PASS — 100% bullets cited `[SRC:...]`, ≥2 options (≥1 non-tech) shown, 0% workflow halt on simulated outage",
            "Validated vs. Unproven": "Validated in synthetic workbench; live underwriter cycle-time reduction (SM-07: ≤130 hrs/yr) requires P1 pilot measurement.",
        },
    ]
    render_full_table(val_rows)

    st.divider()
    st.subheader("Immutable Append-Only Audit Log (CTL-03 / `audit_log.jsonl`)")
    events = read_audit_events(fleet_id=fleet["fleet_id"])
    if events:
        render_full_table(events)
    else:
        st.info("No human approval events logged for this fleet yet. Approve Gates 1–4 in Tabs 2 & 4 to populate the audit trail.")

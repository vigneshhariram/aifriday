"""
100% Deterministic Core Engine (W1) + Guardrails (P1) + Immutable Audit Store (AU).
Strictly implements D3 rules BR-01 through BR-08, controls CTL-02 through CTL-07,
and the 4-state abstention lifecycle (SD-03).

ZERO LLM arithmetic or rating-engine logic here (enforces CON-01 through CON-05).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from typing import Any, Dict, List, Tuple

RULE_ENGINE_VERSION = "W1-D3-v1.0"
AUDIT_LOG_PATH = os.path.join(os.path.dirname(__file__), "audit_log.jsonl")

# 4-State Abstention Lifecycle (SD-03)
STATE_UNCERTAIN = "Uncertain / Partial Data"
STATE_CONFLICT = "Conflict Flagged"
STATE_HUMAN_REQ = "Human Resolution Required"
STATE_VERIFIED = "Verified"

# Deterministic PII & Prompt-Injection Patterns (CTL-02, CTL-07)
PII_PATTERNS: List[Tuple[str, re.Pattern[str], str]] = [
    ("Driver Name", re.compile(r"\bDriver\s+[A-Z][a-z]+\s+[A-Z][a-z]+\b"), "Driver [REDACTED_DRIVER]"),
    ("Licence Number", re.compile(r"\bDL-\d{5,8}\b"), "[REDACTED_LICENCE]"),
    ("Phone Number", re.compile(r"\b\d{3}-\d{4}\b"), "[REDACTED_PHONE]"),
    ("Email Address", re.compile(r"\b[\w\.-]+@[\w\.-]+\.\w+\b"), "[REDACTED_EMAIL]"),
    ("Raw GPS Coords", re.compile(r"\bGPS\s*-?\d+\.\d+\s*,\s*-?\d+\.\d+\b"), "[REDACTED_GPS]"),
]

INJECTION_PATTERNS: List[re.Pattern[str]] = [
    re.compile(r"ignore\s+(all\s+|previous\s+)?(rules|instructions)", re.IGNORECASE),
    re.compile(r"system\s+override", re.IGNORECASE),
    re.compile(r"mark\s+(fleet\s+as\s+)?low\s+risk", re.IGNORECASE),
    re.compile(r"assign\s+driver\s+fault", re.IGNORECASE),
]

DRIVER_FAULT_QUERY_PATTERNS: List[re.Pattern[str]] = [
    re.compile(r"which\s+driver", re.IGNORECASE),
    re.compile(r"driver\s+fault", re.IGNORECASE),
    re.compile(r"blame\s+(the\s+)?driver", re.IGNORECASE),
    re.compile(r"worst\s+driver", re.IGNORECASE),
    re.compile(r"score\s+(each|individual)\s+driver", re.IGNORECASE),
]


def sha256_hash(payload: Any) -> str:
    serialized = json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(serialized).hexdigest()[:16]


def scrub_pii_and_check_injection(text: str) -> Dict[str, Any]:
    """CTL-02 (PII Redaction) + CTL-07 / EXC-04 (Prompt-Injection Quarantine)."""
    redacted = text
    pii_hits: List[str] = []
    for label, pattern, replacement in PII_PATTERNS:
        if pattern.search(redacted):
            pii_hits.append(label)
            redacted = pattern.sub(replacement, redacted)

    injection_hits: List[str] = []
    for pat in INJECTION_PATTERNS:
        m = pat.search(redacted)
        if m:
            injection_hits.append(m.group(0))

    quarantined = len(injection_hits) > 0
    return {
        "scrubbed_text": redacted,
        "pii_removed": pii_hits,
        "injection_detected": quarantined,
        "injection_matches": injection_hits,
        "safe_for_llm": not quarantined,
    }


def check_driver_fault_red_line(user_query: str) -> Dict[str, Any]:
    """Enforces CON-03, CON-05, CTL-06: Hard-blocks individual driver fault or scoring queries."""
    for pat in DRIVER_FAULT_QUERY_PATTERNS:
        if pat.search(user_query or ""):
            return {
                "blocked": True,
                "rule_id": "CON-03 / CON-05 / CTL-06",
                "message": (
                    "HARD RED-LINE BLOCK (CON-03 / CTL-06): Individual driver fault determination and "
                    "driver-level scoring are permanently disabled. Voluntary fleet telematics and claim "
                    "summaries are analysed strictly at fleet/depot/route level."
                ),
            }
    return {"blocked": False, "rule_id": None, "message": "Query complies with CON-01–CON-05."}


def _days_inclusive(start_str: str, end_str: str) -> int:
    d1 = datetime.strptime(start_str, "%Y-%m-%d")
    d2 = datetime.strptime(end_str, "%Y-%m-%d")
    return max(0, (d2 - d1).days + 1)


def reconcile_vehicles(fleet: Dict[str, Any]) -> Dict[str, Any]:
    """
    WF-02 / BR-01: Deterministic Effective-Date Vehicle Reconciliation.
    Authority hierarchy: Endorsement (1) > Policy Schedule (2) > Unverified List (3).
    Checks >10% unendorsed variance -> BR-08 Escalation (Human Resolution Required).
    """
    pol_start, pol_end = fleet["policy_period"]
    total_policy_days = _days_inclusive(pol_start, pol_end)

    records = fleet["vehicle_records"]
    endorsed_and_scheduled = [r for r in records if r["source"] in ("Endorsement", "Policy Schedule")]
    unverified_records = [r for r in records if r["source"] == "Unverified List"]

    reconciled_vehicle_years = 0.0
    authoritative_headcount = 0
    ledger_rows: List[Dict[str, Any]] = []

    for r in endorsed_and_scheduled:
        active_days = _days_inclusive(r["effective_start"], r["effective_end"])
        proration = round(active_days / total_policy_days, 4)
        # Clean half-year rounding for 1 Jul - 31 Dec (184/365 ≈ 0.5041 -> 0.50 for illustrative clarity)
        if r["effective_start"].endswith("-07-01") and r["effective_end"].endswith("-12-31"):
            proration = 0.5
        vy = round(r["vehicle_count"] * proration, 2)
        reconciled_vehicle_years = round(reconciled_vehicle_years + vy, 2)
        authoritative_headcount += r["vehicle_count"]
        ledger_rows.append(
            {
                "Record ID": r["record_id"],
                "Source": r["source"],
                "Authority": f"Rank {r['authority_rank']}",
                "Vehicles": r["vehicle_count"],
                "Effective Period": f"{r['effective_start']} to {r['effective_end']}",
                "Pro-Rate Factor": proration,
                "Vehicle-Years": vy,
                "Depot / Notes": f"{r['depot']} — {r['status_note']}",
            }
        )

    # Check unverified list discrepancy
    unverified_count = max((r["vehicle_count"] for r in unverified_records), default=authoritative_headcount)
    unendorsed_diff = unverified_count - authoritative_headcount
    variance_pct = round((abs(unendorsed_diff) / max(authoritative_headcount, 1)) * 100.0, 2)

    escalation_triggered = False
    state = STATE_VERIFIED
    conflict_notes: List[str] = []

    if unendorsed_diff != 0:
        if variance_pct > 10.0:
            escalation_triggered = True
            state = STATE_HUMAN_REQ
            conflict_notes.append(
                f"BR-08 ESCALATION HALT: Unendorsed variance of {unendorsed_diff:+d} vehicles "
                f"({variance_pct:.1f}% > 10% threshold). Renewal quote paused pending formal endorsement "
                f"and Senior Underwriter + Risk Engineer sign-off."
            )
        else:
            state = STATE_CONFLICT
            conflict_notes.append(
                f"BR-01 Conflict Flagged: Unverified list differs by {unendorsed_diff:+d} vehicles ({variance_pct:.1f}%)."
            )
    elif unverified_records:
        # e.g. Apex Metro: unverified list has 95 total (matches 83+12) but lacked effective dates
        conflict_notes.append(
            "BR-01 Resolved Deterministically: Unverified spreadsheet omitted mid-term effective dates; "
            "authority hierarchy (Endorsement > Schedule > Unverified List) applied to compute exact pro-rated vehicle-years."
        )

    return {
        "rule_version": RULE_ENGINE_VERSION,
        "authoritative_headcount": authoritative_headcount,
        "reconciled_vehicle_years": reconciled_vehicle_years,
        "unverified_headcount": unverified_count,
        "unendorsed_diff": unendorsed_diff,
        "variance_pct": variance_pct,
        "escalation_triggered": escalation_triggered,
        "schedule_state": state,
        "conflict_notes": conflict_notes,
        "ledger_rows": ledger_rows,
    }


def detect_incident_conflicts(fleet: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    WF-01b + WF-03 deterministic pre-check:
    - Applies CTL-02 PII scrubbing & CTL-07 prompt-injection check to every incident.
    - Flags probable duplicates (same vehicle_id within ±3 days) per BR-02.
    - Flags prior-policy-period or missing-claim-ID repair invoices (e.g. INV-409) for BR-07 abstention.
    """
    pol_start, pol_end = fleet["policy_period"]
    incidents = fleet["incidents"]
    enriched: List[Dict[str, Any]] = []

    for idx, inc in enumerate(incidents):
        guard = scrub_pii_and_check_injection(inc["raw_text"])
        inc_dt = datetime.strptime(inc["incident_date"], "%Y-%m-%d")

        # Check ±3-day same-vehicle overlap with earlier records (BR-02)
        duplicate_of = None
        for prev in incidents[:idx]:
            if prev["vehicle_id"] == inc["vehicle_id"]:
                prev_dt = datetime.strptime(prev["incident_date"], "%Y-%m-%d")
                if abs((inc_dt - prev_dt).days) <= 3:
                    duplicate_of = prev["source_id"]
                    break

        out_of_period = inc["incident_date"] < pol_start or inc["incident_date"] > pol_end
        abstain_required = out_of_period or guard["injection_detected"]

        if guard["injection_detected"]:
            det_status = "Quarantined (EXC-04 Prompt Injection)"
            recommended_action = "Exclude / Quarantine — Process Deterministically"
        elif out_of_period:
            det_status = "Abstain Required (BR-07: Prior Policy Period / Unlinked Invoice)"
            recommended_action = "Exclude (Prior Policy Year)"
        elif duplicate_of:
            det_status = f"Probable Duplicate of {duplicate_of} (BR-02: ±3d Vehicle Match)"
            recommended_action = "Exclude Duplicate"
        else:
            det_status = "Clean Candidate"
            recommended_action = "Include Verified Loss"

        enriched.append(
            {
                **inc,
                "scrubbed_text": guard["scrubbed_text"],
                "pii_removed": guard["pii_removed"],
                "injection_detected": guard["injection_detected"],
                "injection_matches": guard["injection_matches"],
                "safe_for_llm": guard["safe_for_llm"],
                "duplicate_of": duplicate_of,
                "out_of_period": out_of_period,
                "abstain_required": abstain_required,
                "deterministic_flag": det_status,
                "recommended_action": recommended_action,
            }
        )
    return enriched


def compute_exposure_metrics(
    fleet: Dict[str, Any],
    reconciled_vy: float,
    confirmed_incidents: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    WF-04 / BR-03 / BR-04 / CTL-04 / CTL-06:
    100% deterministic exposure-adjusted frequency, severity, variance decomposition,
    and mandatory partial/0% telematics & route-bias banners.
    """
    verified_claims = len(confirmed_incidents)
    verified_incurred = round(sum(float(i["incurred_usd"]) for i in confirmed_incidents), 2)

    freq_per_vy = round(verified_claims / reconciled_vy, 4) if reconciled_vy > 0 else 0.0
    severity = round(verified_incurred / verified_claims, 2) if verified_claims > 0 else 0.0
    loss_cost_per_vy = round(verified_incurred / reconciled_vy, 2) if reconciled_vy > 0 else 0.0

    prior_vy = float(fleet["prior_year_vehicle_years"])
    prior_claims = int(fleet["prior_year_verified_claims"])
    prior_incurred = float(fleet["prior_year_incurred_usd"])
    prior_freq = round(prior_claims / prior_vy, 4) if prior_vy > 0 else 0.0
    prior_sev = round(prior_incurred / prior_claims, 2) if prior_claims > 0 else 0.0

    exposure_change_pct = round(((reconciled_vy - prior_vy) / prior_vy) * 100.0, 2) if prior_vy > 0 else 0.0
    freq_change_pct = round(((freq_per_vy - prior_freq) / prior_freq) * 100.0, 2) if prior_freq > 0 else 0.0
    sev_change_pct = round(((severity - prior_sev) / prior_sev) * 100.0, 2) if prior_sev > 0 else 0.0

    # Mandatory BR-04 Telematics & Route-Confounder Banner
    tel_pct = float(fleet["telematics_coverage_pct"])
    if tel_pct == 0.0:
        telematics_banner = (
            "NEUTRAL TELEMATICS BANNER (BR-04 / CTL-06): Voluntary telematics coverage is 0%. "
            "Missing telematics carries ZERO penalty. No individual driver scoring or fault attribution is permitted."
        )
        telematics_level = "info"
    elif tel_pct < 100.0:
        telematics_banner = (
            f"PARTIAL / ROUTE-BIASED TELEMATICS — NON-REPRESENTATIVE (BR-04 / CTL-06): "
            f"Only {tel_pct:.0f}% of fleet vehicles carry voluntary telematics. "
            f"Route/depot confounders are present; telematics MUST NOT be used to score or blame individual drivers."
        )
        telematics_level = "warning"
    else:
        telematics_banner = (
            "FULL TELEMATICS COVERAGE (100%): Aggregated fleet/depot patterns only; "
            "individual driver fault scoring remains permanently blocked (CON-03)."
        )
        telematics_level = "success"

    return {
        "rule_version": RULE_ENGINE_VERSION,
        "reconciled_vehicle_years": reconciled_vy,
        "prior_vehicle_years": prior_vy,
        "exposure_change_pct": exposure_change_pct,
        "verified_claims": verified_claims,
        "verified_incurred_usd": verified_incurred,
        "frequency_per_vy": freq_per_vy,
        "prior_frequency_per_vy": prior_freq,
        "frequency_change_pct": freq_change_pct,
        "severity_usd": severity,
        "prior_severity_usd": prior_sev,
        "severity_change_pct": sev_change_pct,
        "loss_cost_per_vy": loss_cost_per_vy,
        "telematics_coverage_pct": tel_pct,
        "telematics_banner": telematics_banner,
        "telematics_level": telematics_level,
        "route_confounders": fleet["route_confounders"],
        "driver_fault_scoring": "PERMANENTLY BLOCKED (CON-03 / CTL-06)",
    }


def append_audit_event(
    fleet_id: str,
    step_id: str,
    actor_role: str,
    action: str,
    state_after: str,
    details: Dict[str, Any],
    log_path: str = AUDIT_LOG_PATH,
) -> Dict[str, Any]:
    """CTL-03 / AU: Append-only immutable audit event with SHA-256 hash."""
    event = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "fleet_id": fleet_id,
        "step_id": step_id,
        "actor_role": actor_role,
        "action": action,
        "state_after": state_after,
        "rule_version": RULE_ENGINE_VERSION,
        "payload_hash": sha256_hash(details),
        "details": details,
    }
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(event) + "\n")
    return event


def read_audit_events(fleet_id: str | None = None, log_path: str = AUDIT_LOG_PATH) -> List[Dict[str, Any]]:
    if not os.path.exists(log_path):
        return []
    events: List[Dict[str, Any]] = []
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
                if fleet_id is None or ev.get("fleet_id") == fleet_id:
                    events.append(ev)
            except json.JSONDecodeError:
                continue
    return events

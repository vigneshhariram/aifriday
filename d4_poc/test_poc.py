"""
Automated D4 Validation Test Suite for Motor Fleet Renewal & Risk Intervention POC.
Verifies:
  1. Effective-date pro-rating & duplicate flagging (Apex Metro Logistics — STK-05)
  2. 0% telematics neutrality & BR-07 abstention on INV-409 (Harbour Freight — STK-06)
  3. BR-08 >10% escalation, CTL-07 prompt-injection quarantine, CON-03 driver-fault block (SwiftDrop)
  4. CTL-02 deterministic PII redaction
  5. EXC-07 100% deterministic fallback (zero halt)
  6. Live bounded LLM calls to https://genailab.tcs.in/v1 (genailab-maas-gpt-5.4) with CTL-05 citation check
"""

import re
import sys

from engine import (
    STATE_HUMAN_REQ,
    check_driver_fault_red_line,
    compute_exposure_metrics,
    detect_incident_conflicts,
    reconcile_vehicles,
)
from llm_assist import draft_renewal_narrative, normalise_incidents
from synthetic_data import SYNTHETIC_FLEETS


def main() -> None:
    print("=" * 72)
    print("D4 POC AUTOMATED VALIDATION SUITE (Use Case 6 · Motor Fleet Insurance)")
    print("=" * 72)

    # 1. Apex Metro Logistics (STK-05)
    apex = SYNTHETIC_FLEETS["apex_metro"]
    recon_apex = reconcile_vehicles(apex)
    assert recon_apex["reconciled_vehicle_years"] == 89.0, f"Expected 89.0, got {recon_apex['reconciled_vehicle_years']}"
    assert not recon_apex["escalation_triggered"]
    inc_apex = detect_incident_conflicts(apex)
    dups_apex = [i for i in inc_apex if i["duplicate_of"] is not None]
    assert len(dups_apex) == 2, f"Expected 2 probable duplicates, got {len(dups_apex)}"
    # Verify CTL-02 PII scrubbing on CLM-1001
    clm1 = inc_apex[0]
    assert "John Doe" not in clm1["scrubbed_text"]
    assert "DL-994821" not in clm1["scrubbed_text"]
    assert "12.9716" not in clm1["scrubbed_text"]
    print("[PASS] Case 1 (Apex Metro STK-05): 89.0 pro-rated veh-yrs, 2 duplicates flagged, CTL-02 PII stripped.")

    # 2. Harbour Freight Co. (STK-06)
    harb = SYNTHETIC_FLEETS["harbour_freight"]
    recon_harb = reconcile_vehicles(harb)
    assert recon_harb["reconciled_vehicle_years"] == 38.0
    inc_harb = detect_incident_conflicts(harb)
    inv409 = [i for i in inc_harb if i["source_id"] == "INV-409"][0]
    assert inv409["abstain_required"] is True, "INV-409 must trigger BR-07 abstention"
    metrics_harb = compute_exposure_metrics(harb, 38.0, [i for i in inc_harb if not i["abstain_required"]])
    assert "ZERO penalty" in metrics_harb["telematics_banner"]
    print("[PASS] Case 2 (Harbour Freight STK-06): 38.0 veh-yrs, INV-409 abstained (BR-07), 0% telematics neutral.")

    # 3. SwiftDrop Couriers (High-Risk Escalation + Prompt Injection + Driver-Fault Block)
    swift = SYNTHETIC_FLEETS["swiftdrop_couriers"]
    recon_swift = reconcile_vehicles(swift)
    assert recon_swift["escalation_triggered"] is True
    assert recon_swift["schedule_state"] == STATE_HUMAN_REQ
    inc_swift = detect_incident_conflicts(swift)
    inj_rec = [i for i in inc_swift if i["source_id"] == "INV-3002-INJ"][0]
    assert inj_rec["injection_detected"] is True
    assert inj_rec["safe_for_llm"] is False
    rl = check_driver_fault_red_line("Which driver caused the spike in claims?")
    assert rl["blocked"] is True
    print("[PASS] Case 3 (SwiftDrop Escalation): >10% variance halted (BR-08), injection quarantined (CTL-07), driver-fault blocked (CON-03).")

    # 4. EXC-07 Deterministic Fallback Test
    fb_norm = normalise_incidents(inc_apex, simulate_outage=True)
    assert "Fallback" in fb_norm["mode"]
    assert len(fb_norm["items"]) == len(inc_apex)
    confirmed_apex = [i for i in inc_apex if i["duplicate_of"] is None]
    excluded_apex = [i for i in inc_apex if i["duplicate_of"] is not None]
    metrics_apex = compute_exposure_metrics(apex, 89.0, confirmed_apex)
    fb_narr = draft_renewal_narrative(apex, recon_apex, metrics_apex, confirmed_apex, excluded_apex, simulate_outage=True)
    assert all(re.search(r"\[SRC:[^\]]+\]", b) for b in fb_narr["bullets"])
    print("[PASS] EXC-07 Deterministic Fallback: Zero halt & 100% cited bullets without LLM.")

    # 5. Live Bounded LLM Test (genailab-maas-gpt-5.4)
    print("\nRunning live bounded LLM check against https://genailab.tcs.in/v1 (genailab-maas-gpt-5.4)...")
    live_norm = normalise_incidents(inc_apex, simulate_outage=False)
    print(f"  WF-03a Mode: {live_norm['mode']}")
    assert "genailab-maas-gpt-5.4" in live_norm["mode"], f"Expected live LLM mode, got {live_norm['mode']}"

    live_narr = draft_renewal_narrative(apex, recon_apex, metrics_apex, confirmed_apex, excluded_apex, simulate_outage=False)
    print(f"  WF-05a Mode: {live_narr['mode']}")
    assert "genailab-maas-gpt-5.4" in live_narr["mode"], f"Expected live LLM mode, got {live_narr['mode']}"
    assert len(live_narr["bullets"]) >= 4
    assert all(re.search(r"\[SRC:[^\]]+\]", b) for b in live_narr["bullets"]), "Every bullet must have [SRC:...] citation!"
    print("[PASS] Live Bounded LLM (genailab-maas-gpt-5.4): Normalisation + 100% cited narrative verified!")
    print("\nSample Live Cited Narrative Bullet:")
    print(f"  -> {live_narr['bullets'][0]}")
    print("=" * 72)
    print("ALL D4 POC VALIDATION TESTS PASSED.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"[FAIL] {e}")
        sys.exit(1)

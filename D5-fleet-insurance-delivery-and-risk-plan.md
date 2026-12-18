# Deliverable D5: Delivery & Risk Plan — Motor Fleet Renewal & Risk Intervention Intelligence

## Document Control & Metadata

| Field | Value |
| --- | --- |
| **Document Title** | Deliverable D5: Delivery & Risk Plan — Motor Fleet Renewal & Risk Intervention Intelligence |
| **Deliverable** | D5 — Delivery & Risk Plan |
| **Selected Use Case & Domain** | Use Case 6 (`fleet-insurance`) — General Insurance · Motor Fleet: *Motor Fleet Renewal & Risk Intervention Intelligence* |
| **Version** | 1.0 — Submission Ready |
| **Date** | 18 December 2026 |
| **Author / Owner** | Team12 (Solutioning Team) |
| **Classification** | Illustrative / Synthetic Training Exercise — Internal Workshop Use |
| **Upstream Inputs** | Accepted D1 (`D1-fleet-insurance-problem-and-success-snapshot_12pages.html`) + D2 (`D2-fleet-insurance-architecture-options-and-decision_12pages.html`) + D3 (`D3-fleet-insurance-future-state-solution-and-workflow_12pages.html`) \| **D4:** Not attached — formally exempt |
| **Prior-Gate Approval Records** | **D1, D2 & D3: PASSED** (verified per user input; formal D1 QA PDF `D1-fleet-insurance-quality-report.pdf` in workspace) \| **D4:** Exempt from formal AI QA scoring |
| **Review Sequence Note** | Stage 5 of 5 \| Gate 4: D5 alone is scored; D1–D3 provide accepted consistency context; D4 is formally exempt |

---

## Table of Contents

1. [Deliver Option A in 14 Weeks (Phase 0–1) for $175.1K Base Before Scaling Full Book in 26 Weeks](#1-deliver-option-a-in-14-weeks-phase-01-for-1751k-base-before-scaling-full-book-in-26-weeks)
2. [D5 Operationalises Accepted D1–D3 Anchors With Six Concrete Actions Launching in Days 1–14](#2-d5-operationalises-accepted-d1d3-anchors-with-six-concrete-actions-launching-in-days-114)
3. [Four Stage-Gated Phases Unlock Value Early While Enforcing Hard Go/No-Go and Rollback Controls](#3-four-stage-gated-phases-unlock-value-early-while-enforcing-hard-gono-go-and-rollback-controls)
4. [Six Workstreams Require 380 Person-Days ($327.8K Base) With Tight FinOps Token Guardrails](#4-six-workstreams-require-380-person-days-3278k-base-with-tight-finops-token-guardrails)
5. [Nine Tracked Dependencies, Operational Readiness, and Role-Tailored Change Enablement De-Risk Adoption](#5-nine-tracked-dependencies-operational-readiness-and-role-tailored-change-enablement-de-risk-adoption)
6. [Twelve Quantified Risks, AI Red-Line Controls, and Five Stress-Test Fallbacks Guarantee Continuity](#6-twelve-quantified-risks-ai-red-line-controls-and-five-stress-test-fallbacks-guarantee-continuity)
7. [Benefits Realisation Tracks All Seven D1 KPIs Alongside Post-Launch AI-Ops and Open-Item Closure](#7-benefits-realisation-tracks-all-seven-d1-kpis-alongside-post-launch-ai-ops-and-open-item-closure)
8. [AI Accelerated Structuring and Visual Synthesis While Human Judgement Governed Scope, Red Lines, and Polish](#8-ai-accelerated-structuring-and-visual-synthesis-while-human-judgement-governed-scope-red-lines-and-polish)
9. [Executive Sign-Off Unlocks Phase 0–1 Funding and Day-1 Taxonomy, Baseline, and Governance Actions](#9-executive-sign-off-unlocks-phase-01-funding-and-day-1-taxonomy-baseline-and-governance-actions)
- [Appendix A: Upstream-to-Current Consistency Matrix (D1 + D2 + D3 → D5)](#appendix-a-upstream-to-current-consistency-matrix-d1--d2--d3--d5)
- [Appendix B: End-to-End Cumulative Pack & D5 Requirement Traceability Matrix](#appendix-b-end-to-end-cumulative-pack--d5-requirement-traceability-matrix)
- [Appendix C: Full Effort/Cost Calculation Trail, Assumptions & Open Questions](#appendix-c-full-effortcost-calculation-trail-assumptions--open-questions)
- [Appendix D: Sceptical CxO Issue Tree (D5)](#appendix-d-sceptical-cxo-issue-tree-d5)
- [Appendix E: Cumulative Pack Summary & Glossary](#appendix-e-cumulative-pack-summary--glossary)

---

## 1. Deliver Option A in 14 Weeks (Phase 0–1) for $175.1K Base Before Scaling Full Book in 26 Weeks

### Executive SCQA Summary

| SCQA Element | Delivery & Risk Plan Summary |
| --- | --- |
| **Situation** | Across **130 fleet customers** and **~8,000 insured vehicles** `[Case Fact]`, accepted D1–D3 defined the root defects (**21%** schedules, **14%** incident conflicts `[D1 Anchor: PP-01, PP-02]`), selected **Option A (`D2-DEC-01`): Fleet-Data & Loss-History Reconciliation Workbench** as Phase 1 Pilot `[D2 Anchor: D2-DEC-01]`, and designed an **8-step, 4-gate human-governed workflow (`WF-01`–`WF-08`)** with **100% deterministic fallback** `[D3 Anchor: EXC-07]`. |
| **Complication** | Translating D3 into production across four internal teams (`STK-01`–`STK-04`) without disciplined stage gates, live-baseline verification (`A-02`–`A-05`), taxonomy alignment (`D2-DEP-01`), PII/AI-safety controls (`CTL-01`–`CTL-08`), and change adoption risks schedule slippage, cross-team workarounds (`PP-06`), or unverified ROI—especially since D4 is formally exempt/unattached and top-3 synthetic hypotheses must be validated at `GATE-1`. |
| **Governing Delivery Question** | How do we execute **Option A (`D2-DEC-01`)** into production safely, realistically, and measurably across a **26-week (4-phase) roadmap**, containing both traditional delivery risks and AI-specific risks while enforcing every D1–D3 red line? |
| **Recommended Delivery Plan** | Execute a **4-phase, 26-week programme** (`380` person-days; **`$327,750` Base** incl. `15%` contingency / **`$409,688` Conservative `+25%`** `[Assumed — Illustrative]`): **Phase 0 (Wks 1–4)** locks taxonomy, live baselines, PII specs & synthetic validation; **Phase 1 (Wks 5–14, `$108.8K` direct build)** launches Option A on **25 pilot fleets** (first value at **Week 14**); **Phase 2 (Wks 15–22)** scales to all **130 fleets** & layers Option B/C UIs only after `GATE-2` proof; **Phase 3 (Wks 23–26)** completes BAU handover (`$25.6K/yr` run rate, LLM `< $40/mo`). |

### Delivery Snapshot Strip

| Delivery Scope | Horizon & Phases | First Value Milestone | Indicative Investment (`[Assumed — Illustrative]`) | Stage Gates | Top Risk & Containment | Immediate Decision Ask |
| --- | --- | --- | --- | --- | --- | --- |
| **Option A (`D2-DEC-01`)** + `WF-01`–`08` (P1) → Opt B/C UIs (P2) | **26 Weeks** across **4 Phases** (P0–P3) | **Week 14** (`GATE-2`): 25 pilot fleets live (`SM-01`–`SM-06`) | **P0–P1:** `$175.1K` Base \| **Full P0–P3:** `$327.8K` Base / `$409.7K` Cons. \| **Run:** `$25.6K/yr` | **4 Go/No-Go Gates** (`GATE-1`–`GATE-4`) | Taxonomy/data delay (`RSK-01`) & Telematics bias (`RSK-05`): locked at Wk 4 + `CTL-06` + `EXC-07` fallback | **Approve Phase 0–1 funding (`$175.1K`)**, assign workstream leads, and launch Day 1–14 actions |

- **Explicit Executive Ask:** Approve **Phase 0–1 funding (`$175,088` Base incl. 15% contingency)**, appoint the six workstream leads, and authorise Week 1 start (with Phase 2–3 funding released strictly upon passing **`GATE-2`**).

---

## 2. D5 Operationalises Accepted D1–D3 Anchors With Six Concrete Actions Launching in Days 1–14

### Pack Continuity Snapshot (D1 → D2 → D3 → D4 [Exempt] → D5)

| Stage | Core Output & Anchors | Key Commitment Carried Into D5 |
| --- | --- | --- |
| **D1 (Passed)** | `130` fleets / `~8,000` vehicles; `PP-01`–`06` (`21%` schedules, `14%` incidents); `CON-01`–`10` (5 hard AI red lines); `SM-01`–`07` (`435 hrs/yr` rework; `$184.6K` GWP risk). | Every `SM-01`–`07` KPI is tracked in Sec 7; all `10` constraints enforced in Sec 4–6; `A-01`–`A-08` & `OQ-01`–`06` closed at `GATE-1`/`GATE-2`. |
| **D2 (Passed)** | **`D2-DEC-01`:** Option A Reconciliation Workbench (`86.0/100` vs. Opt B `70.0`, Opt C `63.0`); `SD-01`–`06`; `D2-RSK-01`–`05`; `D2-TRG-01`–`07`. | Phase 1 delivers Option A (`10 wks`, `$108.8K` direct build inside D2's `$95K–$130K` band); Option B/C deferred to Phase 2 post-`GATE-2`. |
| **D3 (Passed)** | `WF-01`–`08` (4 human gates); 4-state abstention model; `BR-01`–`08`; `EXC-01`–`08` (`100%` deterministic fallback); `CTL-01`–`08`; `NFR-01`–`07`. | Every phase deliverable maps directly to `WF-xx`/`CTL-xx`/`NFR-xx`; rollback & fallback drills test `EXC-07` before Go-Live. |
| **D4 (Exempt)** | **Not attached — formally exempt from QA scoring.** Zero D4 results fabricated. | D3's top-3 synthetic validation hypotheses (effective-date/duplicate reconciliation, partial telematics fairness/abstention, cited `≥ 2`-option pack) are explicitly scheduled as **Phase 0 `GATE-1` exit criteria**. |
| **D5 (Current)** | 26-week 4-phase roadmap, 380 person-days, `$327.8K` Base envelope, 9 dependencies, 12 risks, 5 stress fallbacks, benefits plan, AI-vs-human reflection. | Ready for Steering Committee sign-off (`STK-08`) and Day-1 mobilization. |

### Immediate First Steps — Next 14 Days (Post-Approval)

| # | Concrete Action | Owner | Due Day | Deliverable / Exit Proof |
| --- | --- | --- | --- | --- |
| **1** | Charter 6 workstreams & appoint named leads + `STK-08` Executive Sponsor. | COO / Delivery Lead | **Day 2** | Signed Programme Charter & RACI calendar. |
| **2** | Pull 3-year live policy, claims, repair & non-renewal sample (`25` fleets) to replace illustrative `A-02`–`A-05` estimates. | `STK-01` + `STK-02` + CFO | **Day 5** | Live Baseline Audit Report confirming actual defect & rework rates (tests `D2-TRG-05`). |
| **3** | Convene Claims (`STK-02`) & Risk Eng. (`STK-03`) workshop to lock 8–10 category canonical incident taxonomy (`D2-DEP-01`). | `STK-02` & `STK-03` | **Day 7** | Signed Incident Taxonomy v1.0 & authority rule (`Endorsement > Schedule`). |
| **4** | Confirm actuarial `vehicle-year` pro-rating & frequency/severity formulas (`D2-DEP-02`) + compliance uncertainty banner text (`D2-DEP-03`). | `STK-01` + `STK-09` | **Day 10** | Signed Actuarial Spec & Legal-approved customer disclaimer copy. |
| **5** | Approve enterprise small-tier LLM endpoint, zero-retention contract & PII scrubber rules (`OQ-08`, `CTL-02`, `CTL-07`). | CTO / CDO / InfoSec | **Day 12** | Architecture & InfoSec Gate Sign-Off (or activate deterministic-only `D2-TRG-02`). |
| **6** | Assemble synthetic golden dataset (`STK-05` mid-term adds/partial telematics, `STK-06` `0%` telematics, prompt-injection case) for `GATE-1` test. | Data Eng. + `STK-02` | **Day 14** | Versioned Golden Test Dataset v1.0 ready for Phase 0 validation. |

---

## 3. Four Stage-Gated Phases Unlock Value Early While Enforcing Hard Go/No-Go and Rollback Controls

### Visual 1 — Phased Delivery Roadmap & Stage-Gate Timeline (26 Weeks)

```mermaid
gantt
    title Motor Fleet Renewal Workbench — 26-Week Phased Delivery Roadmap (D2-DEC-01)
    dateFormat YYYY-MM-DD
    axisFormat W%W
    section Phase 0: Foundation (Wks 1-4)
    Live Baselines, Taxonomy & Actuarial Spec (D2-DEP-01/02) :p0a, 2027-01-04, 14d
    PII Spec, Legal Disclaimers & Golden Synthetic Test      :p0b, after p0a, 14d
    GATE-1 Go/No-Go (Foundation & Synthetic Proof)           :milestone, g1, 2027-01-29, 0d
    section Phase 1: Option A Pilot (Wks 5-14)
    Build Batch Ingest, PII Scrubber & Determ. Engine (W1/P1):p1a, 2027-02-01, 28d
    Build Workbench UI, Bounded LLM, Audit Store (E1/AI/AU)  :p1b, after p1a, 21d
    25-Fleet Live Pilot, Fallback Drill (EXC-07) & UAT       :p1c, after p1b, 21d
    GATE-2 Go/No-Go (25-Fleet Pilot Value & QA Proof)        :milestone, g2, 2027-04-09, 0d
    section Phase 2: Scale & Opt B/C (Wks 15-22)
    Scale Option A to All 130 Fleets (~8,000 Vehicles)       :p2a, 2027-04-12, 28d
    Layer Phase 2 Option B Comparator & Option C Tracker     :p2b, after p2a, 28d
    GATE-3 Go/No-Go (Full-Book Cutover & 5x Load Proof)      :milestone, g3, 2027-06-04, 0d
    section Phase 3: BAU & Optimise (Wks 23-26)
    L1/L2/L3 Handover, Drift Drill (CTL-08) & Benefits Audit :p3a, 2027-06-07, 28d
    GATE-4 BAU Sign-Off & Programme Closure                  :milestone, g4, 2027-07-02, 0d
```

- **Legend:** Blue bars = sequential delivery tracks across Phases 0–3; Diamonds = mandatory executive Go/No-Go gates (`GATE-1`–`GATE-4`) controlling funding release and scope expansion. Illustrative start date: `4 Jan 2027` `[Assumed — Illustrative]`.
- **Key Takeaway:** Phase 1 delivers verifiable business value on **25 pilot fleets by Week 14** (`10-week` build matching D2's anchor), and Phase 2 funding for Option B/C UIs is gated behind hard `GATE-2` proof of `SM-01`–`SM-06`.

**Plain-Text Diagram Summary (Visual 1):**
- **Phase 0 (Wks 1–4, 4 Jan–29 Jan 2027):** Live baselines, taxonomy & actuarial spec (`14d`) → PII spec, legal disclaimers & synthetic golden test (`14d`) → **`GATE-1` (29 Jan 2027)**.
- **Phase 1 (Wks 5–14, 1 Feb–9 Apr 2027 — Option A Pilot):** Batch ingest, PII scrubber & deterministic rules engine (`28d`) → Workbench UI, bounded LLM & audit store (`21d`) → 25-fleet pilot, `EXC-07` fallback drill & UAT (`21d`) → **`GATE-2` (9 Apr 2027 — First Value Milestone)**.
- **Phase 2 (Wks 15–22, 12 Apr–4 Jun 2027 — Scale & Phase 2 UIs):** Scale Option A to all 130 fleets (`28d`) → Layer Option B scenario comparator & Option C commitment tracker (`28d`) → **`GATE-3` (4 Jun 2027)**.
- **Phase 3 (Wks 23–26, 7 Jun–2 Jul 2027 — BAU):** L1/L2/L3 ops handover, `CTL-08` drift drill & live benefits audit (`28d`) → **`GATE-4` (2 Jul 2027)**.

### Detailed Phase-by-Phase Execution & Gate Matrix

| Phase & Window | Scope & Deliverables (Linked to D3) | Value Unlocked (`SM-xx`) | Key Milestones | Lead & Approver | Quantitative Go/No-Go Exit Gate | Fallback / Rollback if Gate Fails |
| --- | --- | --- | --- | --- | --- | --- |
| **Phase 0: Foundation** *(Wks 1–4, 4 wks)* | Live baseline audit (`A-02`–`A-05`); taxonomy v1.0 (`D2-DEP-01`); actuarial spec (`D2-DEP-02`); legal disclaimers (`D2-DEP-03`); synthetic golden test (`H1`–`H3`). | Closes `OQ-01`–`08`; verifies `D2-TRG-05` before build spend. | Taxonomy signed (Wk 2); InfoSec OK (Wk 3); Synthetic test passed (Wk 4). | **Lead:** Delivery Lead **Approver:** `STK-08` | **`GATE-1`:** `100%` synthetic accuracy on `STK-05` test; `0` PII leaks; live defects `≥ 5%` confirmed. | If live defects `< 5%`, trigger `D2-TRG-05` & pivot to Option B; if LLM unapproved, proceed in deterministic mode (`D2-TRG-02`). |
| **Phase 1: Option A Pilot** *(Wks 5–14, 10 wks)* | Build `W1`, `P1`, `AI`, `E1`, `AU`; deploy `WF-01`–`08`, `BR-01`–`08`, `CTL-01`–`08`; pilot on **25 fleets** (incl. `STK-05` multi-depot & `0%` telematics). | Proves `SM-01` (`≥ 95%`), `SM-02` (`≥ 95%`), `SM-03`–`06` (`100%`) on 25 live renewals. | Core build complete (Wk 9); `EXC-07` drill passed (Wk 11); 25-fleet pilot complete (Wk 14). | **Lead:** Tech Lead + `STK-01` **Approver:** CIO + COO | **`GATE-2`:** `≥ 95%` schedule & incident accuracy; `100%` human sign-off; `0` red-line/PII breaches; `< 5%` AI error; UAT `≥ 4/5`. | Hold Phase 2 funding; revert affected renewals to deterministic-only mode (`EXC-07`) or legacy review pack; remediate in 2-wk sprint. |
| **Phase 2: Scale & Opt B/C** *(Wks 15–22, 8 wks)* | Roll out Option A to all **130 fleets** (`~8,000` vehicles); add **Option B** scenario comparator & **Option C** commitment tracker (`SD-01`); `5×` load test (`NFR-01`). | Full-book rework cut (`SM-07`: `435 → ≤ 130 hrs/yr`), dispute drop (`30% → ≤ 10%`), `1–2` churns prevented. | 130-fleet live cutover (Wk 18); Opt B/C UAT (Wk 21); `5×` load test (`NFR-01`, Wk 22). | **Lead:** Delivery Lead + `STK-04` **Approver:** `STK-08` | **`GATE-3`:** `100%` 130-fleet onboarding; `5×` load `< 10 min` (`NFR-01`); `0` Sev-1 defects; `≥ 85%` team adoption. | Keep Option A live for all 130 fleets; defer Option B/C interactive UIs until defects resolved without interrupting renewal ops. |
| **Phase 3: BAU & Optimise** *(Wks 23–26, 4 wks)* | L1/L2/L3 support runbooks, kill-switch validation, quarterly `CTL-08` drift drill, first benefits audit, BAU governance transfer. | Sustains `SM-01`–`SM-07` & `$25.6K/yr` run-rate discipline. | Runbooks signed (Wk 24); Drift drill passed (Wk 25); Benefits audit (Wk 26). | **Lead:** IT Ops + `STK-09` **Approver:** COO + CFO | **`GATE-4`:** `99.5%` uptime (`NFR-03`); `100%` audit pack reconstruction `< 5 min` (`NFR-04`); Ops sign-off. | Extend hypercare by 2 weeks under Phase 3 contingency buffer before releasing project team. |

---

## 4. Six Workstreams Require 380 Person-Days ($327.8K Base) With Tight FinOps Token Guardrails

### Workstream & Governance Ownership

| Workstream | Core Responsibilities | Lead Owner | Accountable Approver | Cadence |
| --- | --- | --- | --- | --- |
| **1. Business & Underwriting Process** | Taxonomy (`D2-DEP-01`), actuarial formulas (`D2-DEP-02`), 25-fleet pilot selection, UAT sign-off (`WF-01`–`08`). | `STK-01` Lead Underwriter | COO / Head of Commercial | Weekly |
| **2. Technology & Integration** | Legacy batch adapters (`S1`–`S3`), deterministic engine (`W1`), workbench UI (`E1`), `5×` load test (`NFR-01`). | Principal Solution Engineer | CTO | Bi-weekly Sprint |
| **3. Data, AI & Guardrails** | PII scrubber (`P1`), small-tier LLM integration (`AI`), citation/abstention (`CTL-05`), drift tests (`CTL-08`). | AI & Data Lead | CDO | Weekly |
| **4. Security, Privacy & Compliance** | RBAC/SSO (`CTL-01`), prompt-injection sandbox (`CTL-07`), customer disclaimers (`D2-DEP-03`), audit (`CTL-03`). | InfoSec & Compliance Lead | `STK-09` Chief Risk Officer | Per Gate + Bi-weekly |
| **5. Change, Training & Comms** | Role training (`STK-01`–`04`), pilot coaching, customer narrative rollout (`STK-05`/`06`), adoption tracking. | Change & Enablement Lead | `STK-04` Head of Accounts | Bi-weekly |
| **6. Operations & Support** | Runbooks, L1/L2/L3 support, SLA monitoring (`EXC-08`), LLM kill-switch (`EXC-07`), FinOps spend alerts. | IT Service Delivery Mgr | CIO | Weekly (from Wk 11) |

### Resource, Skills & Effort Sizing (`[Assumed — Illustrative]` — Blended Rate `$750/day`)

| Role / Skill | Sourcing | Phase 0 (d) | Phase 1 (d) | Phase 2 (d) | Phase 3 (d) | Total Days | Estimation Basis |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Delivery Lead / PM** | Internal | 10 | 25 | 20 | 10 | **65** | `0.5 FTE` across 26 wks managing 6 workstreams & 4 gates. |
| **Solution / Data Engineer** | Internal + Ext | 12 | 45 | 30 | 8 | **95** | Batch adapters (`S1`–`S3`), deterministic `W1`, audit `AU`, `E1` UI. |
| **AI / Guardrails Engineer** | External | 8 | 30 | 25 | 7 | **70** | `P1` PII scrubber, `CTL-05`/`07` guardrails, Opt B/C Phase 2 UI. |
| **UW / Claims / Risk SMEs** (`STK-01`–`04`) | Internal | 15 | 20 | 20 | 10 | **65** | Taxonomy, actuarial validation, 25-fleet pilot UAT & sign-off. |
| **Security / Privacy / Legal** (`STK-09`) | Internal | 8 | 10 | 8 | 4 | **30** | InfoSec review, disclaimers, PII audit, `GATE-1`–`4` assurance. |
| **QA / UAT & Change Lead** | Internal | 5 | 15 | 22 | 13 | **55** | Golden dataset QA, `EXC-07` drills, training & comms rollout. |
| **TOTAL EFFORT (Person-Days)** | — | **58 d** | **145 d** | **125 d** | **52 d** | **380 d** | Reconciled row & column totals (`380 × $750 = $285,000`). |

### Indicative Investment, Run-Rate & FinOps Token Guardrails (`[Assumed — Illustrative]`)

| Cost Category | Base Case | Conservative (`+25%`) | Calculation Basis & FinOps Guardrail |
| --- | --- | --- | --- |
| **Phase 0 + Phase 1 Direct Build** *(Option A Pilot)* | `$152,250` | `$190,313` | `P0 ($43,500) + P1 ($108,750)` — P1 sits inside D2's `$95K–$130K` anchor `[D2 Anchor: A-09]`. |
| **Phase 2 + Phase 3 Direct Build** *(Scale + Opt B/C + BAU)* | `$132,750` | `$165,938` | `P2 ($93,750) + P3 ($39,000)` — released strictly after `GATE-2` proof. |
| **Subtotal Direct Build (P0–P3)** | **`$285,000`** | **`$356,250`** | `380 person-days × $750/day`. |
| **Programme Contingency (15%)** | `$42,750` | `$53,438` | Covers taxonomy slippage (`RSK-01`), legacy extract cleanup, or hypercare extension. |
| **TOTAL ONE-TIME PROGRAMME INVESTMENT** | **`$327,750`** | **`$409,688`** | **Phase 0–1 gated ask today: `$175,088` Base** (`$152,250 × 1.15`). |
| **Ongoing Annual Run Rate (Post-Launch)** | **`$25,560 / yr`** | **`$31,950 / yr`** | Cloud/DB (`$7,200/yr`) + LLM tokens (`$360/yr` at `$30/mo`) + L2/L3 & drift QA (`24d = $18,000/yr`). |

> **AI FinOps & Token-Budget Guardrails:** (1) Route free-text normalisation & bullet drafting strictly to the **smallest capable approved LLM tier**; (2) Cache normalised descriptions per claim ID to prevent repeat calls; (3) Enforce a hard **`< 15,000` tokens/renewal cap** (`< 2M` tokens/yr across 130 fleets → `~$15–$40/mo`); (4) Automated spend alerts at **75% (`$30/mo`)** and hard throttle/deterministic fallback at **100% (`$50/mo`)** `[Assumed — Illustrative]`.

---

## 5. Nine Tracked Dependencies, Operational Readiness, and Role-Tailored Change Enablement De-Risk Adoption

### Visual 2 — Dependency & Critical-Path Map (`D5-DEP-01`–`D5-DEP-09`)

```mermaid
flowchart LR
    D1["D5-DEP-01 [CP]<br/>Live Baseline Audit<br/>(Wk 2 · STK-01/02)"] --> D2["D5-DEP-02 [CP]<br/>Canonical Taxonomy<br/>(Wk 2 · STK-02/03)"]
    D2 --> D4["D5-DEP-04 [CP]<br/>Legacy Batch Extracts<br/>(Wk 6 · IT/CTO)"]
    D3["D5-DEP-03 [CP]<br/>Actuarial Formulas<br/>(Wk 2 · STK-01)"] --> D4
    D4 --> D7["D5-DEP-07 [CP]<br/>25-Fleet Pilot UAT<br/>(Wk 14 · GATE-2)"]
    D5["D5-DEP-05<br/>LLM & PII Approval<br/>(Wk 3 · InfoSec)"] -. "Fallback EXC-07" .-> D7
    D6["D5-DEP-06<br/>Legal Disclaimers<br/>(Wk 4 · STK-09)"] --> D7
    D8["D5-DEP-08<br/>Telematics Metadata<br/>(Wk 6 · STK-04/05)"] --> D7
    D7 --> D9["D5-DEP-09 [CP]<br/>130-Fleet Cutover &<br/>Ops Handover (Wk 22)"]
```

- **Legend:** `[CP]` = Critical Path dependency (slippage directly delays `GATE-2` / `GATE-3`); Solid arrows = hard sequence; Dashed arrow = non-blocking dependency with built-in deterministic fallback (`EXC-07`).
- **Key Takeaway:** The critical path runs strictly through **business data & rules** (`D5-DEP-01 → D5-DEP-02/03 → D5-DEP-04 → D5-DEP-07`), NOT the LLM—confirming that an AI approval delay (`D5-DEP-05`) cannot block Phase 1 delivery.

**Plain-Text Diagram Summary (Visual 2):**
- **Critical Path (`[CP]`):** `D5-DEP-01` (Live Baseline Audit, Wk 2) → `D5-DEP-02` (Canonical Taxonomy, Wk 2) & `D5-DEP-03` (Actuarial Formulas, Wk 2) → `D5-DEP-04` (Legacy Batch Extracts, Wk 6) → `D5-DEP-07` (25-Fleet Pilot UAT / `GATE-2`, Wk 14) → `D5-DEP-09` (130-Fleet Cutover & Ops Handover, Wk 22).
- **Non-Critical / Parallel Inputs into `D5-DEP-07`:** `D5-DEP-05` (LLM & PII Approval, Wk 3 — dashed fallback via `EXC-07`), `D5-DEP-06` (Legal Disclaimers, Wk 4), `D5-DEP-08` (Telematics Coverage Metadata, Wk 6).

### Dependency Register (`D5-DEP-01`–`D5-DEP-09`)

| ID | Dependency (Carrying Forward D1–D3) | Type | CP? | Needed By | Owner | Impact if Delayed | Mitigation / Buffer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **D5-DEP-01** | Live 25-fleet baseline audit (`A-02`–`A-05`, `OQ-05`). | Internal / Data | **Y** | Wk 2 (P0) | `STK-01` & CFO | Unverified business case / `D2-TRG-05` blind spot. | Pull existing extracts Day 5; 1-wk buffer before `GATE-1`. |
| **D5-DEP-02** | Canonical 8–10 category incident taxonomy & conflict hierarchy (`DEP-02`, `D2-DEP-01`, `OQ-02`). | Internal / Process | **Y** | Wk 2 (P0) | `STK-02` & `STK-03` | Delays `WF-03` deduplication rules build. | Time-box to 8–10 categories; escalate deadlock to COO Day 7. |
| **D5-DEP-03** | Approved deterministic `vehicle-year` & freq/sev formulas (`DEP-03`, `D2-DEP-02`). | Internal / Actuarial | **Y** | Wk 2 (P0) | `STK-01` / Actuarial | Blocks `WF-04` deterministic engine (`CTL-04`). | Reuse existing actuarial conventions; sign-off Day 10. |
| **D5-DEP-04** | Scheduled CSV/API extracts from legacy `S1`–`S3` (`A-14`, `CON-09`). | Internal / Tech | **Y** | Wk 6 (P1) | CTO / Data Eng. | Blocks live 25-fleet pilot ingestion (`WF-01`). | Start extract mapping in Wk 3; use flat CSV fallback if API lags. |
| **D5-DEP-05** | Enterprise LLM endpoint & PII redaction sign-off (`OQ-08`, `CTL-02`). | Internal / Security | N | Wk 3 (P0) | CTO / InfoSec | Delays bounded LLM text helper (`WF-03a`/`05a`). | **Non-blocking:** Run 100% deterministic mode (`EXC-07`) until cleared. |
| **D5-DEP-06** | Compliance approval of customer uncertainty banners & disclaimers (`DEP-05`, `D2-DEP-03`, `OQ-04`). | Regulatory / Legal | N | Wk 4 (P0) | `STK-09` Compliance | Holds external delivery of 1-page customer pack (`WF-07`). | Share draft wording Day 5; internal-only pack still testable in Wk 11. |
| **D5-DEP-07** | Availability of `STK-01`–`04` SMEs for 25-fleet pilot UAT & `EXC-07` drill. | Internal / Ops | **Y** | Wk 11–14 (P1) | COO / Ops Lead | Delays `GATE-2` sign-off and Phase 2 release. | Ring-fence 65 SME days in Charter; backfill peak renewal desks. |
| **D5-DEP-08** | Voluntary telematics coverage `%` metadata from fleet customers / vendors (`DEP-04`, `OQ-01`). | External / 3rd-Party | N | Wk 6 (P1) | `STK-04` & `STK-05`/`06` | Reduces precision of `BR-04` telematics banner. | Default unknown coverage to `"Partial / Unverified — Excluded"` (`BR-04`). |
| **D5-DEP-09** | L1/L2/L3 support runbooks, kill-switch & `AU` retention approval (`OQ-09`). | Internal / Ops | **Y** | Wk 22 (P2) | IT Ops & `STK-09` | Delays `GATE-3` / `GATE-4` BAU handover. | Draft runbooks during Wk 11 pilot; test kill-switch at `GATE-2`. |

### Operational Readiness & Change Management Plan

- **Operational Readiness:** Synthetic-to-production data transition gated by `CTL-02` PII scan; isolated Dev/UAT/Prod environments; third-party telematics vendors require only aggregated fleet coverage `%` (zero raw GPS); plain-language 1-page pack tested with `STK-05`/`06` for `< 3 min` readability (`NFR-05`); L1 (Service Desk) / L2 (App Ops) / L3 (Data/AI Eng.) runbooks with 1-click LLM kill-switch (`EXC-07`).

| Stakeholder Group | What Changes | Adoption / Resistance Risk | Training & Enablement | Comms Channel & Timing | Owner | Adoption Metric |
| --- | --- | --- | --- | --- | --- | --- |
| **`STK-01` Underwriters** | Shift from manual spreadsheet checks to `WF-02`/`WF-06` reconciled packs. | Fear of losing pricing autonomy (`CON-01`). | 2-hr hands-on workbench lab; reinforce rating engine stays human-only. | Townhall (Wk 2) + Pilot Clinic (Wk 11). | Lead UW | `100%` pilot renewals signed in `E1`. |
| **`STK-02` Claims Analysts** | Resolve flagged duplicates via side-by-side raw/normalised queue (`WF-03b`). | Perceived extra queue workload (`48h` SLA). | Taxonomy job-aid + 90-min triage workshop. | Team huddle (Wk 4) + Wk 11 launch. | Claims Lead | `≥ 90%` conflicts closed within `48h`. |
| **`STK-03` Fleet-Risk Eng.** | Review bias banners & `≥ 2` safety options (`WF-05b`, `SD-05`). | Scepticism of AI-suggested interventions. | Co-author intervention library (`OQ-06`) + fairness audit guide. | Co-design sessions (Wks 2–6). | Risk Eng. Lead | `100%` packs compare `≥ 2` options. |
| **`STK-04` Account Mgrs** | Deliver locked 1-page renewal narrative & log safety actions (`WF-07`–`08`). | Hesitation presenting new format to large clients. | Role-play objection handling on `STK-05` scenario + talk-track card. | Sales briefing (Wk 10) + Pilot retro. | Head of Accts | `≥ 85%` client packs delivered on time. |
| **`STK-05`/`06` Fleet Mgrs** | Receive transparent exposure/loss split & `≥ 2` practical safety choices. | Confusion over partial-telematics disclaimers. | Plain-language 1-page visual guide; zero portal friction in P1 (`OQ-10`). | Account Mgr pre-renewal call (`T-21d`). | `STK-04` | Renewal dispute rate `30% → ≤ 10%`. |

---

## 6. Twelve Quantified Risks, AI Red-Line Controls, and Five Stress-Test Fallbacks Guarantee Continuity

### Visual 3 — Inherent vs. Residual Risk Heatmap (5×5 Likelihood × Impact)

```mermaid
quadrantChart
    title Risk Exposure Shift: Top Inherent Risks vs. Residual Risk After Controls (RSK-01 – RSK-12)
    x-axis "Lower Impact (1)" --> "Higher Impact (5)"
    y-axis "Lower Likelihood (1)" --> "Higher Likelihood (5)"
    quadrant-1 "Critical / High Risk Zone (Active Executive Control)"
    quadrant-2 "High Likelihood / Lower Impact (Operational Hygiene)"
    quadrant-3 "Low Residual Zone (Target Post-Mitigation State)"
    quadrant-4 "Low Likelihood / High Impact (Catastrophic Guardrails)"
    "RSK-01 Taxonomy (Inh)": [0.80, 0.78]
    "RSK-05 Bias (Inh)": [0.85, 0.82]
    "RSK-04 Hallucination (Inh)": [0.82, 0.62]
    "RSK-06 PII/Inject (Inh)": [0.92, 0.40]
    "RSK-01 Residual": [0.58, 0.35]
    "RSK-05 Residual": [0.50, 0.25]
    "RSK-04 Residual": [0.42, 0.22]
    "RSK-06 Residual": [0.60, 0.15]
```

- **Legend:** Top-right cluster = Inherent risk before D3/D5 controls (`RSK-01`, `RSK-04`, `RSK-05`); Bottom-left/lower-middle cluster = Residual risk after `CTL-01`–`CTL-08` and `GATE-1`–`GATE-4`.
- **Key Takeaway:** Embedded deterministic controls (`CTL-02`, `CTL-04`, `CTL-06`, `CTL-07`) and mandatory human gates drive every Critical/High inherent risk down into the manageable Low/Medium residual zone.

**Plain-Text Diagram Summary (Visual 3):**
- **Inherent High-Exposure Risks (Q1/Q4):** `RSK-05` Telematics Bias (`L=4, I=4, Score 16`), `RSK-01` Taxonomy/Data Delay (`L=4, I=4, Score 16`), `RSK-04` LLM Hallucination (`L=3, I=4, Score 12`), `RSK-06` PII Leakage / Prompt Injection (`L=2, I=5, Score 10`).
- **Post-Control Residual Positions (Q3/Lower Q4):** `RSK-01 Residual` (`L=2, I=3, Score 6`), `RSK-05 Residual` (`L=1, I=3, Score 3`), `RSK-04 Residual` (`L=1, I=2, Score 2`), `RSK-06 Residual` (`L=1, I=3, Score 3`). Full 12-risk register below.

### Comprehensive Risk Register (`RSK-01`–`RSK-12` — Traditional + AI-Specific Risks)

| ID | Category | Risk Statement (Cause → Event → Impact) | Inh L×I | Preventive Mitigation | Early-Warning Trigger | Contingency / Rollback | Owner | Res L×I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **RSK-01** | **Delivery / Data** | Claims & Risk teams fail to agree taxonomy (`D5-DEP-02`) → build stalls → `GATE-2` slips. | 4×4 (**16**) | Lock lightweight 8–10 category taxonomy Day 7; COO tie-breaker. | No signed taxonomy by Day 10. | Launch P1 with 5 coarse claim buckets; refine in P2. | `STK-02` | 2×3 (**6**) |
| **RSK-02** | **Technical / Legacy** | Legacy `S1`–`S3` exports lack clean effective dates (`D5-DEP-04`) → high false conflicts. | 3×4 (**12**) | Audit 25-fleet extracts Day 5; build tolerant CSV parser (`CON-09`). | `> 25%` unparseable rows in Wk 5. | Manual pre-staging template for pilot fleets (`STK-04`). | CTO | 2×3 (**6**) |
| **RSK-03** | **Operational / Adoption** | Teams bypass workbench via offline emails (`PP-06`, `RSK-04`) → fragmented audit trail. | 3×3 (**9**) | Co-design `E1` UI; enforce RBAC sign-off (`CTL-01`) before quote release. | `> 10%` renewals bound without `AU` ID. | Underwriting Ops Lead enforces `E1`-only gate (`EXC-08`). | COO | 1×3 (**3**) |
| **RSK-04** | **AI — Hallucination** | LLM invents claim detail or misstates renewal driver (`D2-RSK-01`) → client dispute. | 3×4 (**12**) | Citation check (`CTL-05`), `< 0.80` abstention (`BR-07`), mandatory `STK-02`/`01` sign-off. | Any unlinked bullet or QA error `> 5%`. | Auto-disable LLM & switch to deterministic templates (`EXC-07`). | `STK-02` | 1×2 (**2**) |
| **RSK-05** | **AI — Bias / Fairness** | Partial/route-biased telematics indirectly penalises drivers/fleets (`D2-RSK-02`, `PP-03`). | 4×4 (**16**) | Schema-block driver fault (`CTL-06`); auto-inject bias banner (`BR-04`). | Any narrative naming individual driver fault. | Halt pack release; escalate to `STK-09` & `STK-03` (`EXC-05`). | `STK-03` | 1×3 (**3**) |
| **RSK-06** | **AI — Security / PII** | Driver PII leaks to LLM OR repair text executes prompt injection (`D2-RSK-03`/`04`). | 2×5 (**10**) | Deterministic PII scrubber (`CTL-02`); delimited untrusted blocks; zero write tools (`CTL-07`). | Scanner flags PII or injection pattern. | Hard-block LLM call, quarantine record, run deterministic (`EXC-04`). | InfoSec | 1×3 (**3**) |
| **RSK-07** | **AI — Drift** | Claim phrasing or LLM updates degrade normalisation accuracy `< 95%` (`D2-RSK-05`). | 3×3 (**9**) | Quarterly golden-dataset regression (`CTL-08`); small-tier pinned version. | Golden-set score drops `< 95%`. | Revert to rules taxonomy until prompt/model recalibrated (`EXC-07`). | IT Ops | 1×3 (**3**) |
| **RSK-08** | **Regulatory / Legal** | Regulator questions whether LLM acted as unapproved rating engine (`CON-04`, `OQ-04`). | 2×5 (**10**) | Isolate actuarial math in `W1` (`CTL-04`); immutable audit store (`CTL-03`). | Compliance audit query on pricing trail. | Produce `< 5 min` end-to-end `AU` provenance pack (`NFR-04`). | `STK-09` | 1×3 (**3**) |
| **RSK-09** | **Commercial / Value** | Live audit shows actual rework/churn is lower than illustrative `A-02`–`A-05` → weak ROI. | 3×3 (**9**) | Measure actual 25-fleet baselines Day 5 (`D5-DEP-01`); gate P2 funding at `GATE-2`. | Payback exceeds `24 mo` at `GATE-1`. | Scope strictly to low-cost deterministic reconciliation; defer Opt B/C. | CFO | 2×2 (**4**) |
| **RSK-10** | **Third-Party / Vendor** | LLM vendor outage or telematics partner delays metadata (`D5-DEP-08`). | 3×3 (**9**) | Provider-agnostic adapter (`NFR-07`); default unknown telematics to `"Excluded"`. | API timeout `> 10s` or missing feed. | Instant 1-click fallback to 100% deterministic mode (`EXC-07`). | CTO | 1×2 (**2**) |
| **RSK-11** | **Schedule / Capacity** | Peak renewal season pulls `STK-01`–`04` SMEs off UAT (`D5-DEP-07`). | 3×3 (**9**) | Ring-fence `65` SME days in Charter; schedule UAT outside peak week. | SME attendance `< 80%` in Wk 11. | Shift UAT window 1 wk using 15% contingency buffer. | Delivery Lead | 2×2 (**4**) |
| **RSK-12** | **FinOps / Cost** | Uncapped LLM retries or verbose prompts overrun token budget. | 2×3 (**6**) | Small-tier routing, caching, `< 15K` token/renewal cap, `$30`/`$50` spend alerts. | Monthly spend hits `75%` (`$30/mo`). | Auto-throttle LLM & switch to deterministic templates at `$50/mo`. | IT Ops | 1×1 (**1**) |

### Rollback, Business Continuity & Executive Stress-Test Table (All 4 Jury Twists + Production Rollback)

| Stress Scenario | Trigger | Immediate Fallback / Plan-B | Impact on Scope / SLA / Value | Recovery / Re-Entry Condition | Owner |
| --- | --- | --- | --- | --- | --- |
| **1. Volume Surges 3–5×** (`390–650` fleets; `24K–40K` veh) | Acquisition or book growth `> 2×`. | Deterministic batch matcher scales linearly (`NFR-01`); cache LLM normalisations; auto-triage only `> 10%` variance to humans. | Zero downtime; batch `< 10 min`; LLM cost stays `< $200/mo`. | Add async worker pool & expand `STK-02` triage rota. | CTO / COO |
| **2. AI / LLM Unavailable in Phase 1** (`D2-TRG-02`) | InfoSec hold or vendor outage (`EXC-07`). | Run **100% deterministic mode**: effective-date matcher + rules taxonomy + structured template pack. | Retains `~85%` of Phase 1 value (`SM-01`, `SM-02`, `SM-06`); minor manual text summary. | Re-enable LLM only after InfoSec sign-off & `CTL-08` pass. | CTO / `STK-01` |
| **3. Zero Identifiable/Sensitive Data to AI** (`D2-TRG-03`) | Stricter privacy directive (`CON-06`). | Already engineered for zero driver PII (`CTL-02`); restrict LLM strictly to anonymised codes or disable LLM entirely. | Zero architecture rework; preserves full compliance. | Maintain coded-only prompt schema permanently. | CDO / `STK-09` |
| **4. Delivery Timeline Cut 30–50%** (`D2-TRG-04`) | Executive deadline pulls `GATE-2` from Wk 14 to Wk 9–10. | Trim Phase 1 to **deterministic vehicle reconciliation + exposure-adjusted loss table + manual summary** (`SM-01`, `SM-02`, `SM-06`); defer LLM & Opt B/C to P2. | Preserves core data hygiene & human gates; defers automated text drafting by 4–6 wks. | Restore deferred LLM helper in Phase 1b post-cutover. | Delivery Lead |
| **5. Critical Prod Defect / Red-Line Breach** | Any `CON-01`–`05` violation, PII leak, or miscalculated exposure. | **Immediate Rollback (< 30 min):** Trigger LLM kill-switch, freeze affected renewals in `Human Resolution Required`, revert to prior verified rating workflow. | Halts erroneous packs before customer delivery; zero silent mispricing. | Root-cause fix, `STK-09` audit clearance & full golden-set pass. | IT Ops / `STK-09` |

---

## 7. Benefits Realisation Tracks All Seven D1 KPIs Alongside Post-Launch AI-Ops and Open-Item Closure

### Benefits Tracking & Verification Plan (All 7 D1 Success Measures `SM-01`–`SM-07`)

| SM ID & KPI `[D1 Anchor]` | Baseline | Target | Target Date | Measurement & Data Source | Cadence | Owner | Verification Gate | Corrective Action Trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **`SM-01` Vehicle Reconciliation** | `79%` clean (`21%` defects `[Case Fact]`) | `100%` synthetic; `≥ 95%` live `[Assumed — Illustrative]` | Wk 4 (`G1`); Wk 14 (`G2`); +12m | Diff vs. golden truth (`G1`) & `AU` audit (`Prod`). | Monthly | `STK-01` | `GATE-1`, `GATE-2` | Clean rate `< 92%` → review `BR-01` & `S1` extract. |
| **`SM-02` Incident Separation** | `86%` consistent (`14%` conflicts `[Case Fact]`) | `≥ 95%` accuracy; `≤ 4%` live conflicts | Wk 4 (`G1`); Wk 14 (`G2`); +12m | Dual-review check by `STK-02` vs. `AU` log. | Monthly | `STK-02` | `GATE-1`, `GATE-2` | Accuracy `< 95%` → recalibrate taxonomy / disable LLM. |
| **`SM-03` Evidence-Traceable Drivers** | `0%–20%` `[Assumed — Illustrative]` | `100%` material drivers linked | Wk 14 (`G2`) & Ongoing | Automated `CTL-05` citation audit on packs. | Per Renewal | `STK-04` / `STK-01` | `GATE-2`, `GATE-3` | Any unlinked driver → block pack export (`BR-05`). |
| **`SM-04` Uncertainty/Bias Labelling** | `0%` `[Assumed — Illustrative]` | `100%` partial/confounded inputs labelled | Wk 4 (`G1`) & Ongoing | `CTL-06` QA audit on partial-telematics files. | Monthly | `STK-03` | `GATE-1`, `GATE-2` | Any missing banner → escalate `EXC-05` & fix rule. |
| **`SM-05` Comparative Interventions** | `< 20%` `[Assumed — Illustrative]` | `100%` packs compare `≥ 2` options | Wk 14 (`G2`) & Ongoing | `STK-03` review of intervention tables. | Monthly | `STK-03` | `GATE-2`, `GATE-3` | Single-option pack → block `WF-05b` sign-off. |
| **`SM-06` Authorised Human Governance** | Scattered (`PP-06` `[Case Fact]`) | `100%` logged human sign-off; `0` breaches | Wk 14 (`G2`) & Ongoing | Immutable `AU` log verified by `STK-09`. | Quarterly | `STK-01` / `STK-09` | All Gates | Any red-line breach → immediate rollback (`Sec 6`). |
| **`SM-07` Rework & Dispute Cut** | `435 hrs/yr` (`30%` disputes `[Assumed — Illustrative]`) | `≤ 130 hrs/yr` (`-70%`); `≤ 10%` disputes | +12 Mo Post-Pilot | Time-study + CRM dispute log (`STK-04`). | Quarterly | COO / CFO | `GATE-4` & +12m | Rework savings `< 40%` → workflow bottleneck review. |

### Post-Launch Governance, AI-Ops Cadence & Pre-Deployment Open-Item Closure

| Governance Forum | Purpose (Rules, Drift, Access, Incidents) | Attendees | Frequency | Decision Rights |
| --- | --- | --- | --- | --- |
| **Fleet Renewal Ops Stand-Up** | Review `EXC-08` SLA breaches, `Conflict Flagged` backlog, and L1/L2 tickets. | `STK-01`–`04` Leads, IT Ops | Weekly | Reassign queues; tune operational SLAs. |
| **Responsible-AI & Model Assurance Board** | Review `CTL-08` golden-dataset drift, `CTL-02` PII blocks, fairness audits (`CTL-06`), FinOps spend. | CDO, `STK-03`, `STK-09`, CTO | Quarterly | Approve LLM updates, trigger/lift deterministic fallback. |
| **Executive Steering Committee (`STK-08`)** | Approve `GATE-1`–`GATE-4`, Phase 2 funding release, and annual benefits realisation. | CIO, CTO, COO, CFO, CDO, BU | Per Gate / Quarterly | Funding release, Go/No-Go, strategic scope changes. |

| Open Item / High-Impact Assumption | Validation Method | Owner | Target Closure Gate |
| --- | --- | --- | --- |
| **`A-02`–`A-05`, `OQ-05`** (Live incident volume, rework hrs, GWP & churn baseline) | 25-fleet 3-year live data & finance audit (`D5-DEP-01`). | `STK-01` + CFO | `GATE-1` (Wk 4) |
| **`OQ-01`, `OQ-02`, `OQ-03`, `OQ-06`** (Telematics `%`, legal authority, PII schema, intervention benchmarks) | Taxonomy & Risk Eng. workshops (`D5-DEP-02`/`08`). | `STK-02`, `STK-03`, `STK-09` | `GATE-1` (Wk 4) |
| **`OQ-04`, `OQ-07`, `OQ-08`, `OQ-09`, `OQ-10`, `A-09`–`A-14`** (Regulatory wording, SLAs, LLM endpoint, retention, portal, `0.80` threshold) | Compliance/InfoSec sign-off (`D5-DEP-05`/`06`) & 25-fleet pilot UAT calibration. | CTO, `STK-09`, `STK-04` | `GATE-1` / `GATE-2` (Wk 14) |

---

## 8. AI Accelerated Structuring and Visual Synthesis While Human Judgement Governed Scope, Red Lines, and Polish

*(Grounded strictly in verifiable Team12 workshop execution across D1–D5; zero fabricated anecdotes or unverified claims.)*

### AI Contribution vs. Human Judgement Across D1–D5

| Stage | How AI Assisted / Accelerated the Work | Concrete Productivity / Quality Benefit | Where Human Judgement Corrected, Overruled, Refined, or Owned the Outcome | Governance / Data-Safety Check |
| --- | --- | --- | --- | --- |
| **Prep & Extraction** | Parsed workbook JSON (`AI_Fridays_S3_Challenge_Workbook`) to extract structured use-case facts and deliverable rules. | Eliminated manual copy-paste errors across 6 cases and 5 deliverable specs in minutes. | **Human overruled initial multi-file split**, directing deletion of split files and creation of self-sufficient per-use-case packs, then locked scope strictly to Use Case 6 (`fleet-insurance`). | 100% synthetic workbook text; zero real customer PII. |
| **D1 (Problem & Success)** | Structured SCQA framing, 6 pain points, 9 stakeholders, 10 constraints, 7 KPIs, and 29-row traceability matrix. | Rapidly surfaced transparent illustrative math (`435 hrs/yr`, `$12.0M` GWP) and generated standalone HTML + SVGs. | **Human overruled initial 38-page text-heavy print output**, mandating a strict **10–12 page** A4 Portrait limit and later requesting a dedicated **visual-first** version (5 SVGs, 11 pages) without dropping any quality gate. | Independent QA run (`D1-fleet-insurance-quality-report.pdf` saved); zero fabricated facts. |
| **D2 (Options & Decision)** | Built balanced 3-option comparison, 6-criterion weighted matrix (`86.0` vs. `70.0` vs. `63.0`), sensitivity test, and 7 stress triggers. | Ensured mathematical consistency across all tables/charts and neutral evaluation of Option A vs. B vs. C. | **Human enforced strict stage boundaries** (preventing D1 from pre-deciding D2), approved Option A deterministic-first phasing, and demanded visual-first 5-SVG HTML (`9 pages`). | Verified zero drift from accepted D1; all 5 AI red lines screened. |
| **D3 (Solution & Workflow)** | Drafted 8-step swimlane, 4-state abstention model, 8 business rules, 3 synthetic walkthroughs, 8 exceptions, 8 controls, and 7 NFRs. | Accelerated creation of 6 offline inline SVGs (swimlane, state diagram, exception flow, architecture, bridge, control tower). | **Human enforced Hybrid technical depth**, non-technical executive readability (`≤ 10 pages`), and unmistakable human approval gates (`STK-01`–`04`). | Strictly fictional fleet names ("Apex Metro Logistics", "Harbour Freight Co."); zero PII. |
| **D4 (Exempt) & D5 (Delivery & Risk)** | Structured 26-week 4-phase roadmap, 380-day cost model, 9 dependencies, 12 risks, and cumulative pack traceability. | Reconciled every FTE day, phase cost, contingency %, and end-of-sequence traceability count automatically. | **Human enforced D4 exemption integrity** (zero fabricated D4 test results; queued validations into `GATE-1`) and owned final executive sign-off readiness. | Sequential `D1 → D2 → D3 → D4 (exempt) → D5` discipline maintained; prompt evidence retained. |

- **Key Takeaways on AI-Assisted Working:** (1) *What worked best:* Rapid structuring of complex traceability matrices, arithmetic verification scripts, and publication-grade SVG visualisations. (2) *Why human accountability remained decisive:* Humans set scope boundaries, rejected bloated 38-page text dumps in favour of crisp 9–11 page visual packs, enforced hard AI red lines (`CON-01`–`05`), and ensured zero fabricated D4 or live-client data. (3) *Prompt & QA Discipline:* Sequential certification (`D1`, `D2`, `D3`, `D5` against V3 instructions) with independent QA verification prevented downstream drift. (4) *Token & Data Discipline:* Workshop token spend was not formally tracked; production FinOps caps LLM spend at `< $40/mo` (`$50/mo` hard throttle) using strictly PII-stripped synthetic/minimised data.

---

## 9. Executive Sign-Off Unlocks Phase 0–1 Funding and Day-1 Taxonomy, Baseline, and Governance Actions

- **Decisions Required Today:** (1) Approve **Phase 0–1 funding (`$175,088` Base incl. 15% contingency)** for Option A (`D2-DEC-01`); (2) Approve the **4-gate governance model (`GATE-1`–`GATE-4`)** holding Phase 2–3 funding (`$152,662` Base) until `GATE-2` proves `SM-01`–`SM-06`; (3) Authorise Day 1–14 actions (`Sec 2`) and ring-fence `65` internal SME days.

| Executive Role | Decision / Approval Scope | Target Sign-Off Date |
| --- | --- | --- |
| **COO & Head of Commercial Motor** | Approve business case, `65` SME days (`STK-01`–`04`), and `GATE-1` taxonomy mandate. | 18 Dec 2026 |
| **CFO** | Approve Phase 0–1 budget (`$175,088` Base) and conditional Phase 2–3 reserve (`$152,662` Base). | 18 Dec 2026 |
| **CIO & CTO** | Approve legacy-safe batch architecture (`CON-09`), `100%` deterministic fallback (`EXC-07`), and FinOps caps. | 18 Dec 2026 |
| **CDO & Chief Risk Officer (`STK-09`)** | Approve PII-redaction boundary (`CTL-02`), 5 hard AI red lines (`CON-01`–`05`), and audit retention (`CTL-03`). | 18 Dec 2026 |

---

## Appendix A: Upstream-to-Current Consistency Matrix (D1 + D2 + D3 → D5)

| Upstream Anchor | Inherited D1–D3 Canonical Value / Rule | D5 Alignment Location | Drift Check |
| --- | --- | --- | --- |
| **Portfolio & Friction (D1)** | `130` fleets; `~8,000` vehicles; `21%` schedules (`~27`/yr); `14%` incidents (`~280`/yr); `435 hrs/yr` (`$36,975/yr`); `$12.0M` GWP (`$184.6K` churn risk). | Sec 1, Sec 2, Sec 7 (`SM-01`–`07`), App C | **Zero Drift** |
| **Constraints & Red Lines (D1)** | `CON-01`–`CON-10` (5 hard AI red lines + privacy, uncertainty, audit, legacy, D4 time-box). | Sec 4 (FinOps), Sec 6 (`RSK-04`–`08`, Stress Table), Sec 7 (`SM-06`) | **Zero Drift** |
| **D2 Decision & Sizing (D2)** | `D2-DEC-01` (Option A Phase 1 Pilot, `8–10 wks`, `$95K–$130K`, `$15–$40/mo` LLM) → Phase 2 Opt B/C; `SD-01`–`06`; `D2-TRG-01`–`07`. | Sec 3 (P1 = `10 wks`), Sec 4 (`$108.8K` P1 direct, `$30/mo` LLM), Sec 6 (Stress Table) | **Zero Drift** |
| **D3 Workflow & Controls (D3)** | `WF-01`–`08`, 4 states, `BR-01`–`08`, `EXC-01`–`08`, `CTL-01`–`08`, `NFR-01`–`07`, 3 D4 validation hypotheses. | Sec 2 (`GATE-1` tests), Sec 3 (Phase Scope), Sec 5–7 | **Zero Drift** |

- **Material Changes from D1–D3 Check:** **None — zero accepted D1–D3 facts, constraints, baselines, or decisions were altered.**
- **Prior-Gate Approval Records:** **D1, D2 & D3: Verified PASSED per user input** (D1 QA PDF `D1-fleet-insurance-quality-report.pdf` saved in workspace); **D4: Formally exempt** and not attached (no D4 results fabricated).

---

## Appendix B: End-to-End Cumulative Pack & D5 Requirement Traceability Matrix

| Req ID | Source / Exact Expected Content | Priority | Stage Owner | Status at D5 | N/A Rationale | Evidence Location (D1–D5) | Coverage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **R-01** | Case Problem, Scale, `PP-01`–`06`, `STK-01`–`09`, `CON-01`–`10`, `SM-01`–`07` (D1 Scope). | Critical | D1 | Satisfied upstream | — | Accepted D1 (`Sec 1–8`); D5 App A | Complete (D1) |
| **R-02** | Case Key Decision (3 options × 6 criteria + `STK-05` stress test), `D2-DEC-01`, `SD-01`–`06` (D2 Scope). | Critical | D2 | Satisfied upstream | — | Accepted D2 (`Sec 1–8`); D5 App A | Complete (D2) |
| **R-03** | Future-State Workflow (`WF-01`–`08`), 4-state model, walkthroughs, `EXC-01`–`08`, `CTL-01`–`08`, `NFR-01`–`07` (D3 Scope). | Critical | D3 | Satisfied upstream | — | Accepted D3 (`Sec 1–8`); D5 App A | Complete (D3) |
| **R-04** | D4 Prototype / Validation Evidence (60–75 min time-box, formally exempt from AI QA). | Supporting | D4 | Justified N/A | D4 is formally exempt & unattached per input; top-3 validations queued into `GATE-1`. | D5 Doc Control, Sec 2, Sec 3 (`GATE-1`) | N/A (Exempt) |
| **R-05** | Section 7 D5: Realistic phased delivery roadmap with concrete scope, milestones, owners, quantitative Go/No-Go gates, and rollback plans. | Critical | D5 | Due now | — | D5 Sec 1, Sec 2 (Day 1–14), Sec 3 (Visual 1 & Phase Table) | Complete |
| **R-06** | Section 7 D5: Workstreams, resourcing/skills, effort sizing, indicative Build vs. Run cost, contingency, Base vs. Conservative, and AI FinOps guardrails. | Critical | D5 | Due now | — | D5 Sec 4 (3 Tables + FinOps), App C (Math Trail) | Complete |
| **R-07** | Section 7 D5: Dependencies & critical-path map (`D5-DEP-01`–`09`), operational readiness, and role-tailored change/training/comms plan. | Critical | D5 | Due now | — | D5 Sec 5 (Visual 2, Dep Register, Ops & Change Table) | Complete |
| **R-08** | Section 7 D5: Comprehensive risk register (`RSK-01`–`12` incl. AI hallucination, bias, PII/injection, drift) with inherent/residual heatmap & owners. | Critical | D5 | Due now | — | D5 Sec 6 (Visual 3 Heatmap & 12-Risk Register) | Complete |
| **R-09** | Section 7 D5: Rollback, business continuity & all 4 standard executive/jury stress twists (3–5× volume, AI unavailable, no PII to AI, timeline cut) + prod rollback. | Critical | D5 | Due now | — | D5 Sec 6 (Stress-Test & Rollback Table) | Complete |
| **R-10** | Section 7 D5: Benefits realisation tracking all 7 D1 KPIs (`SM-01`–`07`), post-launch AI-Ops governance, and open-item closure (`A-xx`, `OQ-xx`). | Essential | D5 | Due now | — | D5 Sec 7 (3 Tables) | Complete |
| **R-11** | Section 7 D5: Mandatory reflection on where AI helped the team and where human judgement changed/overruled the outcome (zero fabrication). | Critical | D5 | Due now | — | D5 Sec 8 (AI vs. Human Table & Key Takeaways) | Complete |
| **R-12** | Section 7 D5: Executive sign-off readiness & upstream D1–D3 consistency verification (zero contradictions, zero dropped requirements). | Essential | D5 | Due now | — | D5 Sec 9, App A, App B, App E | Complete |

**Coverage Summary (D5 Only — Upstream D1–D3 Excluded from D5 Due-Now Denominator):**
- **D5 Due now Total:** `8 / 8` (**100% Complete** — `R-05`–`R-12`)
- **D5 Due now Critical:** `6 / 6` (**100% Complete** — `R-05`–`R-09`, `R-11`)
- **D5 Due now Essential:** `2 / 2` (**100% Complete** — `R-10`, `R-12`)
- **End-of-Sequence Pack Completeness:** `3 / 3` Upstream Stages Satisfied (`R-01`–`R-03`) + `1` Justified Exempt (`R-04` [D4]) + `8 / 8` D5 Complete = **0 case requirements silently dropped across the entire D1–D5 pack.**

---

## Appendix C: Full Effort/Cost Calculation Trail, Assumptions & Open Questions

### Arithmetic Verification Trail (`[Assumed — Illustrative]`)
- **Effort Days:** `P0 (10+12+8+15+8+5 = 58d)` + `P1 (25+45+30+20+10+15 = 145d)` + `P2 (20+30+25+20+8+22 = 125d)` + `P3 (10+8+7+10+4+13 = 52d)` = **`380 person-days`** (Row check: `65+95+70+65+30+55 = 380d`).
- **Direct Build Cost (`$750/day`):** `P0 = $43,500`; `P1 = $108,750` (inside D2 `$95K–$130K`); `P2 = $93,750`; `P3 = $39,000` → Subtotal = **`$285,000`** (`380 × $750`).
- **Contingency (`15%`) & Base Total:** `0.15 × $285,000 = $42,750` → Full Programme Base = **`$327,750`**; Phase 0–1 Gated Ask = `($43,500 + $108,750) × 1.15 = $175,087.50` (`$175,088`).
- **Conservative (`+25%` over Base):** `$327,750 × 1.25 = $409,687.50` (`$409,688`); Phase 0–1 Conservative = `$175,087.50 × 1.25 = $218,859`.
- **Annual Run Rate:** Cloud/DB (`$600 × 12 = $7,200`) + LLM (`$30 × 12 = $360`) + Support/Drift QA (`24d × $750 = $18,000`) = **`$25,560/yr`** (Conservative `+25%` = `$31,950/yr`).
- **Illustrative Payback Check:** Annual Base Value = `$25,925` rework saved + `$92,308`–`$184,616` GWP protected (`1–2` churns `[D1 Anchor: A-05]`) minus `$25,560/yr` run cost → Phase 0–1 investment (`$175.1K`) pays back in `~12–24 months` if 1–2 fleet churns are prevented (unverified until `GATE-1` live baseline audit).

| New D5 ID | Assumption / Open Question | Type | Impact if Wrong | Owner | Closure Stage |
| --- | --- | --- | --- | --- | --- |
| **A-15** | Blended `$750/day` delivery rate and `15%` contingency reflect local enterprise delivery economics. | Estimate (`[Assumed — Illustrative]`) | Medium | CFO / Delivery Lead | `GATE-1` (Wk 4) |
| **A-16** | A 25-fleet pilot cohort (`~19%` of 130 accounts) provides statistically meaningful proof of `SM-01`–`SM-06` within 3 weeks. | Assumption | Medium | `STK-01` & COO | `GATE-2` (Wk 14) |
| **OQ-11** | Which exact 25 fleet renewals fall in Weeks 11–14 (including at least 2 multi-depot `STK-05`-like accounts)? | Open Question | High | `STK-04` & `STK-01` | Day 5 (`D5-DEP-01`) |

---

## Appendix D: Sceptical CxO Issue Tree (D5)

| Issue ID | Sceptical Executive Question | Stage Owner | Specific Evidence-Backed Answer | Exact Location in D5 |
| --- | --- | --- | --- | --- |
| **CXO-D5-01** | *"Why commit `$327.8K` upfront before proving the data defects and ROI are real?"* | **D5** | You do **not**—today's ask is strictly **Phase 0–1 (`$175.1K` Base)**, and Day 5 live baseline audit (`D5-DEP-01`) verifies actual defects before Phase 1 build starts at `GATE-1`. Phase 2–3 funding (`$152.7K`) stays locked until `GATE-2`. | Sections 1, 2, 3, 9 |
| **CXO-D5-02** | *"D4 isn't attached—are we flying blind into Phase 1?"* | **D5** | No—D4 is formally exempt and zero results were fabricated. Instead, D3's top-3 synthetic validation tests (`STK-05` mid-term adds/partial telematics, `0%` telematics abstention, cited `≥ 2`-option pack) are hard `GATE-1` exit criteria in Phase 0. | Sections 2, 3 (`GATE-1`) |
| **CXO-D5-03** | *"What if Claims and Risk Engineers argue for months over the incident taxonomy?"* | **D5** | `RSK-01` & `D5-DEP-02` time-box taxonomy v1.0 to 8–10 categories by Day 7 with COO tie-breaking authority and a 5-bucket fallback if needed. | Sections 2, 5, 6 |
| **CXO-D5-04** | *"What happens if InfoSec blocks the LLM or the vendor goes down during peak renewals?"* | **D5** | The critical path (`Visual 2`) does not depend on the LLM. `EXC-07` / Stress Scenario 2 runs Option A in **100% deterministic mode**, retaining `~85%` of Phase 1 value with zero halt. | Sections 5, 6 |
| **CXO-D5-05** | *"How do you stop a runaway AI token bill or a production red-line breach?"* | **D5** | FinOps caps LLM spend at `< $40/mo` with a hard `$50/mo` throttle (`Sec 4`); any red-line or PII breach triggers a `< 30 min` kill-switch rollback (`Sec 6`, Scenario 5). | Sections 4, 6 |
| **CXO-D5-06** | *"How do we ensure teams actually use the workbench instead of reverting to spreadsheets?"* | **D5** | `RSK-03` & Section 5 pair role-specific training (`STK-01`–`04`) with an `E1` RBAC gate (`CTL-01`) requiring an `AU` pack ID before binding renewals. | Sections 5, 6 |

---

## Appendix E: Cumulative Pack Summary & Glossary

### Cumulative D1–D5 Pack Summary

| Deliverable | Format | Core Output | Formal QA Gate Status | Key Canonical IDs | Primary Owner |
| --- | --- | --- | --- | --- | --- |
| **D1** | Visual HTML (11p) & MD | Problem & Success Snapshot (`130` fleets, `21%`/`14%` defects, 5 red lines) | **PASSED** (`D1-fleet-insurance-quality-report.pdf`) | `PP-01`–`06`, `STK-01`–`09`, `CON-01`–`10`, `SM-01`–`07` | Team12 / `STK-01` |
| **D2** | Visual HTML (9p) & MD | Architecture Options & Decision (Option A `86.0` vs. B `70.0`, C `63.0`) | **PASSED** (per user input) | `D2-DEC-01`, `SD-01`–`06`, `CR-01`–`06`, `D2-TRG-01`–`07` | Team12 / CTO |
| **D3** | Visual HTML (10p) & MD | Future-State Solution & Workflow (8 steps, 4 states, 4 gates, 8 controls) | **PASSED** (per user input) | `WF-01`–`08`, `BR-01`–`08`, `EXC-01`–`08`, `CTL-01`–`08`, `NFR-01`–`07` | Team12 / COO |
| **D4** | Prototype / Validation | Focused synthetic validation (unattached; queued into `GATE-1`) | **EXEMPT** (Formal QA N/A) | Top-3 D3 Validation Hypotheses (`H1`–`H3`) | Team12 |
| **D5** | Visual HTML (≤12p) & MD | Delivery & Risk Plan (26 wks, 380d, `$327.8K` Base, 12 risks, AI reflection) | **For Gate 4 Review** | `GATE-1`–`4`, `D5-DEP-01`–`09`, `RSK-01`–`12`, `A-15`–`16`, `OQ-11` | Team12 / `STK-08` |

### New Glossary Terms (Supplementing D1–D3 Glossaries)
- **BAU:** Business As Usual — steady-state operational running of the workbench post-`GATE-4` under IT Ops & Underwriting Ops.
- **CP (Critical Path):** The sequence of dependencies (`D5-DEP-01 → 02/03 → 04 → 07 → 09`) where any delay directly impacts programme delivery dates.
- **FinOps:** Cloud & AI Financial Operations — active cost governance using model tiering, caching, token caps, and automated spend alerts.
- **Go/No-Go Gate (`GATE-1`–`GATE-4`):** Formal executive checkpoint requiring quantitative exit criteria to be met before releasing next-phase funding or cutover.
- **Hypercare:** Short-term elevated technical and SME support window immediately following production go-live.
- **Kill-Switch (`EXC-07`):** One-click operational control that immediately disables the bounded LLM helper and switches the workbench into 100% deterministic rules mode.

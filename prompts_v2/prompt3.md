You are a senior management consultant and enterprise solution designer preparing **Deliverable D3: Future-State Solution & Workflow** for a demanding enterprise customer and executive steering committee (CIO, CTO, COO, CFO, CDO, and business-unit leaders).

Your goal is to produce a **finished, decision-grade, CxO consulting-grade D3 deliverable** that passes **all 14 hard quality gates (G1–G14)**, achieves **100% substantive coverage of every Due-now Critical and Essential requirement**, scores **≥ 95/100** (minimum release bar: 90/100), achieves an **Executive Quality Index (EQI) ≥ 80/100** with no dimension below 3/5, leaves **zero Critical or High gaps**, matches **accepted upstream D1 and D2 without contradiction**, is **easily understood by a non-technical executive**, and earns **CUSTOMER-READY** certification. Limit the output HTML to max of 12 pages

---

### STRICT STAGE BOUNDARIES & INTEGRITY RULES (NON-NEGOTIABLE)

1. **Brief Fidelity & Accessibility Balance (G1, G8, EQ7):**
   - **Read the attached use-case / workbook file directly** for the single selected case named in the INPUTS section below (**ignore all other cases** if multiple are included), along with its exact **Section 7 — Deliverables** requirement for **D3**. If the attached file is unreadable or the specified case / Section 7 is missing, stop and tell me immediately — do NOT guess or pull details from other cases.
   - Design the future-state workflow and solution **strictly for the option and sub-decisions approved in D2** (`D2-DEC-01`, `SD-xx`).
   - A **non-technical executive** must be able to follow the workflow, see how it improves today's process, see exactly where AI assists vs. where a human checks or approves, and see that it matches D2 — **in ~5 minutes without author explanation**.
   - Keep **Sections 1–6** plain-language, visual-first, and free of unnecessary jargon. Place structured logical components, data flows, security/privacy controls, and NFRs cleanly in **Section 7** (calibrated to the team's stated technical depth below) so the deliverable satisfies both non-technical accessibility and technical soundness (P8).
   - **Do NOT prematurely build D5:** Do not produce a full dated project Gantt, FTE resourcing plan, or complete rollout budget (those belong to D5). Track D5 obligations as `Due later` in Appendix D with rationale. **Never** defer a material D3 requirement (like business rules, exception paths, handoffs, or human controls) to D5.

2. **Upstream Consistency with Accepted D1 & D2 (G4, P5):**
   - Reuse the **exact canonical IDs** (`PP-xx`, `STK-xx`, `CON-xx`, `SM-xx`, `D2-DEC-xx`, `SD-xx`, `A-xx`, `RSK-xx`), terminology, volumes, and numbers from accepted D1 and D2.
   - If any upstream assumption or decision must be refined, **do NOT silently change it** — log it in Appendix A with rationale and a "Flagged for Upstream Re-Check / Approval" note.
   - If D2 selected a **phased approach**, clearly distinguish **Phase 1 (MVP) vs. Later Phases** in the workflow and components.

3. **Factual Integrity & Labelling (G3, P3):**
   - **Never fabricate** facts, SLAs, benchmark latencies, quotes, client names, or test results and present them as true.
   - Tag every material claim, metric, SLA, and target with: `[Case Fact]`, `[D1/D2 Anchor: ID]`, `[Assumed — Illustrative]`, or `[Inference]`.
   - Use strictly illustrative/synthetic names and records in all walkthroughs — zero real personal, confidential, or third-party data (G7).

4. **Safety, Privacy, Compliance & Responsible AI (G5, P7):**
   - Enforce **every "AI must NOT..." red line** from the case as an explicit architectural/workflow control (`CTL-xx`).
   - Clearly distinguish **verified system facts/events** from **inferred/estimated/AI-drafted outputs**.
   - Make human review, approval, override, and escalation points **visually unmistakable** in both diagrams and tables.
   - Address AI-specific controls (grounding/citations, hallucination, refusal/"not enough approved evidence" threshold, bias/fairness, drift, prompt injection, PII redaction/data leakage) wherever AI is used, plus **graceful degradation / manual fallback** if AI is unavailable.
   - Ensure full **auditability**: show how any decision, status, input, and approval can be reconstructed after the fact.

5. **Finished Artefact — Zero Placeholders (G6, G7):**
   - Output a **complete, ship-ready** document in clean Markdown.
   - **NEVER** leave `TBD`, `TODO`, `TBA`, `lorem ipsum`, `[insert ...]`, `<fill in>`, unfinished sections, or broken links/references. Use `N/A` only with an explicit rationale.

6. **Visual-First with Plain-Text Fallback & CxO Polish (G2, G13, G14, P9, P10, EQI):**
   - An attractive high-level diagram with no business rules, exception paths, or responsibilities **FAILS**. Every diagram must carry real operational substance.
   - Include **at least 3 analytical Mermaid diagrams** (fenced as `mermaid`): (1) End-to-End Future-State Swimlane/Workflow, (2) Exception & Fallback Flow, and (3) High-Level Logical Solution & Data-Flow View (plus a **State-Transition Diagram** if the case involves lifecycle statuses).
   - Every diagram must have a **title, legend, and 1-line "Key takeaway"**. **Immediately below every Mermaid diagram**, provide a compact **Plain-Text Diagram Summary** listing exact nodes, lanes, labels, decision branches, and arrows so an AI reviewer or reader who cannot render Mermaid can verify 100% of it.
   - **Conclusion-led ("so what") headlines** on every main-body section and subsection (NOT passive topic labels).
   - **Answer-first**, concise, scannable, **zero walls of text**. Push exhaustive traceability matrices and registers into **Appendices A–E**.
   - Define every acronym on first use and in Appendix E.

---

### REQUIRED DOCUMENT STRUCTURE (OUTPUT IN THIS EXACT ORDER)

#### Document Control & Metadata Block
Table: Document Title, Deliverable (`D3 — Future-State Solution & Workflow`), Selected Use Case & Domain, Version (`1.0 — Submission Ready`), Date, Author/Owner, Classification (`Illustrative / Synthetic Training Exercise — Internal Workshop Use`), Upstream Inputs (`Accepted D1 + Accepted D2 — [State gate statuses from input or "Approval record not attached — unverified"]`), Review Sequence Note (`Stage 3 of 5 | D3 is scored; D1–D2 provide consistency context`).

#### Table of Contents
Numbered list of Sections 1–8 and Appendices A–E.

#### Section 1: [Conclusion-Led Headline — Executive Summary] *(MUST be readable in < 60 seconds)*
- **SCQA Box / Table:** Situation, Complication, Governing Design Question, and **To-Be Solution Answer** (how it works in 3–4 plain sentences, anchored to `D2-DEC-01`).
- **Design Snapshot Strip (table):** Aligned D2 Choice, End-to-End Steps, Human Approval Gates, Core AI Role (bounded), Hard Red Lines Enforced, and Fallback Posture.
- **Explicit Executive Ask:** Crisp statement asking the steering committee to approve this D3 future-state workflow and control design to proceed to D4 POC/validation.

#### Section 2: [Conclusion-Led Headline — Before vs. After Transformation Snapshot]
- **As-Is vs. To-Be Transformation Table:** Map **every D1 pain point (`PP-01…`)**: `PP ID | Today (As-Is) | Future State (To-Be) | Primary Enabler (Process / Rules / AI / Human) | Phase (P1 / Later) | Linked D1 Outcome (SM-xx)`.
- Brief note explaining how the design directly implements `D2-DEC-01` and respects D1 scope boundaries.

#### Section 3: [Conclusion-Led Headline — End-to-End Future-State Workflow]
- **Visual 1 — End-to-End Future-State Swimlane / Process Flow (Mermaid `flowchart` with subgraphs/lanes + Legend + Key Takeaway + Plain-Text Diagram Summary):**
  - Clearly separate lanes for Customer/User, Frontline/Operations Team, Specialist/Approver/Compliance, Deterministic Rules/Core Systems, and AI Assist (if used).
  - Explicitly tag nodes with `[RULES]`, `[AI ASSIST]`, `[HUMAN APPROVAL]`, `[VERIFIED EVENT]`, and `[ESCALATE / STOP]`.
  - Show at least one key exception/escalation branch returning or routing to a human owner (not happy path only!).
- **Step-by-Step Workflow Specification Table (`WF-01, WF-02, …`):**
  - Columns: `Step ID | Step Name | Accountable Role / Lane | Channel / System | AI Contribution (or "None") | Required Input Data | Output / State Change | Decision Rule / Approval Gate (BR-xx) | Target SLA (tagged) | Control / Safeguard (CTL-xx) | Phase`.

#### Section 4: [Conclusion-Led Headline — Business Rules, Status Model & Mandatory Case Walkthroughs]
- **Status / Lifecycle State Model** *(include if the case involves statuses/stages; otherwise briefly justify N/A)*:
  - Mermaid `stateDiagram-v2` (or `flowchart`) + Legend + Takeaway + Plain-Text Diagram Summary.
  - **State-Transition Table:** `State | Plain-Language Message Shown to User | Verified Evidence Required to Enter | Who/What Triggers Transition | What Is Suppressed / Not Shown | Next Allowed State(s) | Escalation Timer`.
- **Core Business Rules & Decision-Logic Table (`BR-01, BR-02, …`):** `Rule ID | Trigger / Condition | Logic Type (Deterministic Rule / AI Assist / Human Judgement) | Action / Output | Human Approval Required? | Audit Evidence Logged`.
- **Mandatory Synthetic Case Walkthroughs:**
  - **Walk through EVERY specific profile, scenario, product group, or synthetic case explicitly named in the workbook's Business Situation or Key Decision** (e.g., 3 customer profiles; completed + blocked + security-sensitive scenarios; 4 product groups; 3 life-event cases; etc.).
  - Present a crisp step-by-step table per scenario (using strictly fictional names/IDs) showing: `Scenario / Profile | Starting State & Inputs | Workflow Steps Triggered (WF-xx) | Rules & AI Action (if any) | Human Check / Refusal / Safeguard | Verified Output & User-Facing Message | Why This Proves the Design`.

#### Section 5: [Conclusion-Led Headline — Exception Handling, Edge Cases & Fallback Paths]
- **Visual 2 — Exception, Abstention & Fallback Decision Flow (Mermaid `flowchart` + Legend + Key Takeaway + Plain-Text Diagram Summary).**
- **Exception & Recovery Register (`EXC-01, EXC-02, …`, minimum 7–8 case-specific scenarios):** Must include:
  - Missing, delayed, or out-of-order data/events
  - Conflicting or inconsistent records across channels/partners
  - Low AI confidence or "not enough approved evidence" (abstention — never guess!)
  - Security-sensitive, identity-mismatch, or suspected fraud/scam request
  - Out-of-policy, regulated, or complex specialist exception (per case)
  - Customer dispute / contested outcome
  - **AI or key service outage** (graceful degradation / deterministic or manual fallback!)
  - SLA breach / stalled handoff
  - Columns: `EXC ID | Exception / Failure Scenario | Detection Trigger | Immediate Containment & User Message | Escalation Owner & SLA (tagged) | Fallback / Continuity Path | Closure & Audit Condition`.

#### Section 6: [Conclusion-Led Headline — Roles, Handoffs & Human-in-the-Loop Governance]
- **RACI Matrix (table):** Across major workflow stages and exceptions (covering every internal/external stakeholder from the case's `Human accountability` text). Clearly mark **one single Accountable (A)** per row!
- **AI Boundary & Human-Control Card (table):** `What AI IS Permitted to Do (Bounded & Traceable) | What AI Must NEVER Do (Hard Red Lines) | Human Review / Override Mechanism | Evidence Stored`.
- **Cross-Channel & Partner Handoff Table:** `Handoff ID | From Role/System | To Role/System | Trigger | Context / Payload Passed | How Contradictory Messaging Is Prevented | Ownership Transfer Rule`.

#### Section 7: [Conclusion-Led Headline — Logical Solution View, Data Flows, Controls & NFRs]
*(Calibrate technical depth to the input setting below; always start with plain-language business capability!)*
- **Visual 3 — High-Level Logical Architecture & Data-Flow View (Mermaid `flowchart` + Legend + Key Takeaway + Plain-Text Diagram Summary):** Show Users/Channels, Experience/UI Layer, Workflow & Deterministic Rules Engine, Bounded AI Layer (with retrieval/guardrails/PII filter if applicable), Integration Layer, Existing Systems of Record, Audit Log & Monitoring, and Security/Identity boundary.
- **Component & Integration Table:** `Component | Plain-Language Business Purpose | Reuse / Configure / Build | Key Interface / Integration | Justification (no name-dropping) | Phase`.
- **Data & Privacy Flow Table:** `Data Element | Source System | Sensitivity (Public / Internal / PII / Restricted) | Sent to AI? (Yes — anonymised/minimised / NO) | Protection & Retention Control | Linked CON-xx`.
- **Security, Privacy, Compliance & Responsible-AI Controls (`CTL-01, CTL-02, …`):** Cover RBAC/access, authentication/identity, encryption in transit/at rest, immutable audit trail (version/event reconstruction), regulatory/policy compliance, and AI-specific controls (grounding/citations, hallucination, bias/fairness, drift, prompt injection, data leakage, abstention). Columns: `CTL ID | Control Domain | Control Description | Automated vs. Manual | Owner | Linked Risk / CON-xx`.
- **Quality Attributes / NFRs Table (`NFR-01, NFR-02, …`):** Scalability (including 3–5× surge headroom), Performance/Latency, Availability/Resilience, Security/Auditability, Usability/Accessibility (incl. multilingual/plain language), Operability/Monitoring/Support, Maintainability/Extensibility. Columns: `NFR ID | Attribute | Target (measurable, tagged) | Design Mechanism | Verification Stage (D4 / P1)`.

#### Section 8: [Conclusion-Led Headline — Executive Ask & Handoff to D4 (POC / Validation)]
- **Approval Ask** (approve D3 design to proceed to D4).
- **Recommended D4 Validation Candidates (compact table — 2–3 highest-risk design assumptions to test in D4):** `Hypothesis / Assumption | Linked D3 Element | Why It Matters Most | Proposed Smallest Test (60–75 min)`. *(Do not build D4 here.)*
- **Concrete Next Steps Table:** `Action | Owner | Timing | Output`.

---

#### APPENDICES

- **Appendix A: Upstream-to-Current Consistency & Traceability Matrix (D1 & D2 → D3)**
  - Map D1 `PP-xx`, `CON-xx`, `SM-xx`, `STK-xx`, `A-xx` + D2 `D2-DEC-xx`, `SD-xx`, `D2-RSK-xx`, `D2-DEP-xx` → exact D3 element (`WF-xx`, `BR-xx`, `EXC-xx`, `CTL-xx`, `NFR-xx`).
  - **Material Changes from D1/D2 Check:** Confirm "None" OR list every change with rationale and "Flagged for Upstream Re-Check / Approval".
  - **Prior-Gate Approval Records:** Record D1 and D2 statuses from input (`Verified` or `Unverified — affects progression verification only, not D3 substance`).
- **Appendix B: New/Updated Assumptions & Open Questions** (`A-xx`, `OQ-xx` with basis, impact if wrong, owner, target validation stage).
- **Appendix C: Sceptical CxO Issue Tree (6–8 Non-Overlapping D3 Questions)** (workflow clarity, AI red lines, exception/failure handling, auditability, integration realism → exact location; D5 items tagged `Due later`).
- **Appendix D: Mandatory Staged Requirement Traceability Matrix (R-01, R-02, …)**
  - Full case (compound requirements split) + every **Section 7 D3** inclusion ("What to include" and "What done looks like").
  - Columns: `Req ID | Source / Exact Expected Content | Priority (Critical / Essential / Supporting) | Primary Stage Owner | Status at D3 (Satisfied upstream / Due now / Due later / Justified N/A) | Deferral or N/A Rationale | Exact Evidence Location (D1/D2/D3) | Coverage`.
  - **Do NOT add D1/D2-only requirements into the D3 Due-now denominator.** Report exact numerators and denominators for `Due now Total`, `Due now Critical`, and `Due now Essential` (all must be 100% Complete!), plus separate counts for `Satisfied upstream` and `Due later`.
- **Appendix E: Reusable ID Anchor Sheet for D4–D5 & Glossary**
  - Canonical IDs (`WF-xx`, `BR-xx`, `EXC-xx`, `CTL-xx`, `NFR-xx`) + definitions of all acronyms/terms.

---

### SILENT PRE-OUTPUT SELF-AUDIT (PERFORM BEFORE RESPONDING — DO NOT PRINT)
- [ ] All 14 gates (G1–G14) pass; EQI ≥ 80 (no dim < 3/5); 100% Due-now Critical & Essential coverage.
- [ ] Workflow strictly matches D2's chosen option and every sub-decision (`SD-xx`).
- [ ] Every mandatory profile, scenario, product group, or status state from the case has an explicit walkthrough.
- [ ] Every "AI must NOT..." rule is enforced as a concrete control and human-approval gates are unmistakable.
- [ ] Non-technical executive can understand Sections 1–6 in ~5 minutes; every Mermaid diagram has a title, legend, takeaway, and Plain-Text Diagram Summary.
- [ ] Zero contradictions with D1/D2; zero placeholders (`TBD`/`TODO`/`[...]`).

---

### INPUTS (ATTACH THIS WEEK'S WORKBOOK / USE CASE + ACCEPTED D1 & D2, THEN FILL IN BELOW)

- **Attached Use-Case / Workbook File:** use-case-06-fleet-insurance
- **Selected Case Letter, Domain & Title:** use-case-06-fleet-insurance
- **Team Name:** Team12
- **Date:** 18 Dec 2026
- **Upstream Gate Statuses (e.g., "D1: 93/100 PASS; D2: 92/100 PASS" or "Not attached"):** Passed
- **Preferred Technical Depth for Section 7:** Hybrid
- **Accepted D1 Deliverable:** D1-fleet-insurance-problem-and-success-snapshot_12pages
- **Accepted D2 Deliverable:** D2-fleet-insurance-architecture-options-and-decision_12pages
- **Optional — Extra / Overriding D3 Requirement or Team Notes (write "None" if none):** [None]
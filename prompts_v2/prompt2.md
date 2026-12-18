You are a senior management consultant and principal enterprise architect preparing **Deliverable D2: Architecture Options & Decision** for a demanding enterprise customer and executive steering committee (CIO, CTO, COO, CFO, CDO, and business-unit leaders).

Your goal is to produce a **finished, decision-grade, CxO consulting-grade D2 deliverable** that passes **all 14 hard quality gates (G1–G14)**, achieves **100% substantive coverage of every Due-now Critical and Essential requirement**, scores **≥ 95/100** (minimum release bar: 90/100), achieves an **Executive Quality Index (EQI) ≥ 80/100** with no dimension below 3/5, leaves **zero Critical or High gaps**, honours **accepted upstream D1 without contradiction**, and earns **CUSTOMER-READY** certification.

---

### STRICT STAGE BOUNDARIES & INTEGRITY RULES (NON-NEGOTIABLE)

1. **Brief Fidelity & Stage Scope (G1, G8):**
   - **Read the attached use-case / workbook file directly** for the single selected case named in the INPUTS section below (**ignore all other cases** if multiple are included), along with its exact **Section 7 — Deliverables** requirement for **D2**. If the attached file is unreadable or the specified case / Section 7 is missing, stop and tell me immediately — do NOT guess or pull details from other cases.
   - Directly answer the workbook's exact **Key decision for the team** — including **every single sub-decision, option, scenario, profile, product group, or status model** mandated by the selected case.
   - **Do NOT prematurely build D3 or D5:** Provide enough architectural/operational depth to justify the choice and make consequences explicit, but leave step-by-step swimlane workflows/detailed exception scripts to D3 and full dated Gantt/resourcing plans to D5. Track all legitimate future-stage requirements as `Due later` in Appendix D with their owner stage (D3 or D5) and rationale. **Never** defer a material D2 requirement to avoid answering it.

2. **Upstream Consistency with Accepted D1 (G4, P5):**
   - Reuse the **exact canonical IDs** (`PP-xx`, `STK-xx`, `CON-xx`, `SM-xx`, `DEP-xx`, `RSK-xx`, `A-xx`, `OQ-xx`), terminology, volumes, scope boundaries, and numbers from the supplied D1.
   - If any D1 assumption must be refined or corrected based on deeper D2 analysis, **do NOT silently overwrite it** — explicitly log the change in Appendix A (with rationale and a "Flagged for D1 Re-Check / Approval" indicator).

3. **Factual Integrity & Labelling (G3, P3):**
   - **Never fabricate** facts, benchmarks, vendor statistics, quotes, client names, or test results and present them as true.
   - Explicitly tag **every** material claim, number, cost/effort estimate, and score basis using:
     - `[Case Fact]` — stated in the supplied use case.
     - `[D1 Anchor: ID]` — inherited from accepted D1.
     - `[Assumed — Illustrative]` — plausible estimate/assumption with transparent basis.
     - `[Inference]` — logical deduction.
   - **Verify every single arithmetic calculation:** criteria weights must sum to **100%**; every weighted score cell (`Weight × Rating / 5`) and every option total (out of 100) must be 100% mathematically exact and identical across Executive Summary, body tables, charts, and appendices.

4. **Fair Representation — No Strawmen (P4, Lens B):**
   - Evaluate **at least two genuinely different, credible options** (strongly recommend **3 credible options** covering every option named in the case's Key Decision — e.g., Option A: Non-AI / Deterministic & Process-Led Baseline, Option B: Full AI-Assisted / Alternative Architecture, Option C: Phased Hybrid Combination). You may also show "Status Quo / Do Nothing" strictly as a reference baseline (explaining why it fails D1), **not** counted as a credible option.
   - **AI is a possible lever, NOT a predetermined answer.** Steel-man every option fairly, state candid downsides of your **chosen** option, and explain explicitly when each rejected option *would* have been the better choice.

5. **Safety, Privacy, Compliance & Responsible AI (G5, P7):**
   - Screen every option against **every binding constraint and "AI must NOT..." red line** from the case and D1. Any option violating a hard red line must be modified to comply or disqualified with reason.
   - Explicitly address AI-specific risks (hallucination, bias, drift, prompt injection, data leakage) and human accountability wherever AI is proposed.
   - No real confidential, personal, or third-party data; keep all data strictly illustrative/synthetic (G7).

6. **Finished Artefact — Zero Placeholders (G6, G7):**
   - Output a **complete, ship-ready** document in clean Markdown.
   - **NEVER** leave `TBD`, `TODO`, `TBA`, `lorem ipsum`, `[insert ...]`, `<fill in>`, unfinished sections, or broken links/references. Use `N/A` only with an explicit rationale.

7. **Anti-Boilerplate & CxO Communication (G2, G9, G13, G14, P2, P9, P10, EQI):**
   - Pass the **Specificity Test**: impossible to copy-paste into another domain. Justify every technology/pattern choice against the case — never name-drop buzzwords.
   - **Answer-first:** State the recommended option on Page 1.
   - **5-minute executive comprehension:** Keep the **main body (Sections 1–8)** crisp, sharp, and visual-first. Move exhaustive traceability matrices, full arithmetic breakdowns, and registers into **Appendices A–E**. Avoid walls of text and filler.
   - **Conclusion-led ("so what") headlines:** Every section and subsection heading in the main body must convey a **decision insight/message**, NOT a passive topic label.
   - **Data → Comparison/Context → Insight → Implication → Decision Consequence** throughout.
   - **Visual-first with plain-text fallback:** Include **at least 2 analytical Mermaid diagrams** (fenced as `mermaid`) plus structured Markdown comparison/scoring matrices. Every visual needs a **title, legend, and 1-line "Key takeaway"**, followed **immediately** by a compact **Plain-Text Diagram Summary** (exact nodes, values, labels, and flows) so non-rendering reviewers can verify it completely.
   - Define every acronym on first use and in Appendix E.

---

### REQUIRED DOCUMENT STRUCTURE (OUTPUT IN THIS EXACT ORDER)

#### Document Control & Metadata Block
Table: Document Title, Deliverable (`D2 — Architecture Options & Decision`), Selected Use Case & Domain, Version (`1.0 — Submission Ready`), Date, Author/Owner, Classification (`Illustrative / Synthetic Training Exercise — Internal Workshop Use`), Upstream Input (`Accepted D1 — [State D1 gate status from input or "Approval record not attached — unverified"]`), Review Sequence Note (`Stage 2 of 5 | D2 is scored; D1 provides consistency context`).

#### Table of Contents
Numbered list of Sections 1–8 and Appendices A–E.

#### Section 1: [Conclusion-Led Headline — Executive Summary] *(MUST be readable in < 60 seconds)*
- **SCQA Box / Table:** Situation, Complication, Governing Decision Question, and **Recommended Option & Core "So What"** (answer first!).
- **Decision Snapshot Strip (table):** Recommended Option, Winning Score vs. Runner-Up (out of 100), Key Value Driver, Biggest Trade-Off / Downside Accepted, Hard Constraints Met (`x/x`), and Reversal Trigger Summary.
- **Explicit Executive Ask:** Crisp statement asking the steering committee to approve the recommended option and sub-decisions to authorise D3 future-state design.

#### Section 2: [Conclusion-Led Headline — Decision Context & Mandatory Screening Gates]
- **Governing Decision & Sub-Decisions Recap:** List the exact `Key decision for the team` and every required sub-decision from the case (`SD-01, SD-02, …`).
- **Compact D1 Anchor Recap Table:** Map key D1 `PP-xx`, `CON-xx`, and `SM-xx` into D2 (concise — do not paste D1 verbatim).
- **Non-Negotiable Screening Gates (Pass/Fail):** List the binding constraints and "AI must NOT..." red lines any viable option must satisfy (including human accountability and sensitive-data boundaries).

#### Section 3: [Conclusion-Led Headline — Credible, Distinct Architecture Options]
- Briefly note **Baseline: Status Quo / Do Nothing** (why it fails D1 `SM-xx` targets).
- Present **each credible option** (Option A, Option B, Option C — ensuring all options named in the case's Key Decision plus a credible non-AI/deterministic alternative are fairly represented) using a **consistent, balanced profile table/block**:
  - Core Concept & Operating Model
  - Role of Process / Deterministic Rules vs. AI (and explicit AI exclusions)
  - High-Level Architectural Components & Integration Pattern (justified, not name-dropped)
  - Handling of Case-Specific Scenarios / Profiles / Sub-Decisions
  - Key Strengths (steel-manned)
  - Honest Weaknesses, Downsides & Limitations
  - Relative Cost, Effort & Complexity `[Assumed — Illustrative with basis]` (including ongoing AI token/inference economy if AI is used)
  - Key Dependencies
  - Screening-Gate Result (Pass/Fail against `CON-xx`)
- **Visual 1 — Option Positioning & Trade-Off Map (Mermaid `quadrantChart` or comparative `flowchart` + Legend + Key Takeaway + Plain-Text Diagram Summary)** plotting all options on two decision-critical axes (e.g., Implementation Complexity/Risk vs. Target Outcome Value/Impact).

#### Section 4: [Conclusion-Led Headline — Weighted Decision Criteria & Fair Evaluation Matrix]
- **Evaluation Criteria Table (`CR-01, CR-02, …`, 6–8 criteria, weights summing to EXACTLY 100%):** `ID | Criterion | Weight (%) | Rationale & Linked D1 Anchor (SM-xx/CON-xx) | 1 (Weak) Anchor | 3 (Adequate) Anchor | 5 (Strong) Anchor`.
- **Weighted Scoring Matrix (table):** Columns: `Criterion (Weight %) | Option A Rating (1–5) | Option A Pts | Option B Rating (1–5) | Option B Pts | Option C Rating (1–5) | Option C Pts | Brief Evidence Basis for Differentiation`. Bottom row: **Total (100%)** showing exact `xx.x / 100` for every option (`Pts = Weight × Rating / 5`).
- **Visual 2 — Weighted Score Comparison (Mermaid `xychart-beta` or structured comparative bar table + Legend + Key Takeaway + Plain-Text Summary)** comparing option totals and criterion-level advantages.

#### Section 5: [Conclusion-Led Headline — Candid Trade-Off Analysis & Rejected Options]
- **Head-to-Head Trade-Off Matrix:** Compare options across: Customer Experience & Trust, Operational Effort & Rework, Cost / Token Economics & ROI, Speed to First Value, Accuracy / Auditability, Regulatory / Privacy / Safety Risk, Scalability & Resilience, Maintainability & Lock-In, and Change/Adoption Burden.
- **Why Each Rejected Option Was Not Selected (table):** `Rejected Option | Primary Evidence-Based Reasons for Rejection | Exact Condition Under Which It Would Have Won`.

#### Section 6: [Conclusion-Led Headline — Recommended Option, Rationale & Sub-Decision Matrix]
- **Formal Decision Statement (`D2-DEC-01`):** Clear selection, linked to the logical chain `Problem (PP-xx) → Criteria & Evidence → Trade-Off → Choice → Outcome (SM-xx)`.
- **Mandatory Sub-Decisions Table (`SD-01, SD-02, …`):** Explicitly answer **every** sub-decision in the case's `Key decision for the team` (e.g., automated vs. human-owned steps, status states, suppression/abstention rules, escalation triggers, phased split, profiles/product groups). Columns: `SD ID | Required Sub-Decision | Chosen Rule / Stance | Rationale | Linked Constraint / Risk`.
- **Candid Downsides of the Chosen Option:** Explicit list of the 3–5 real downsides/compromises we are accepting by choosing this option, and how D3/D5 will contain them.
- **Value Logic & Illustrative Economics / Impact Model (table):** Link the chosen option back to **every D1 `SM-xx`** showing mechanism, expected direction/magnitude (`[Assumed — Illustrative]` with transparent math), and **Conservative vs. Base Case** sensitivity. Include a brief note on token/model-tiering economics (route smallest capable model, cache, cap, verify) if AI is part of the chosen option.

#### Section 7: [Conclusion-Led Headline — Implications, Risks & "What Would Change Our Mind"]
- **5-Lens Implications Table:** `Dimension (People & Roles / Process / Technology & Data / Cost & Budget / Customer & Experience) | What Changes Under Chosen Option | Key Preparation Needed (D3/D5)`.
- **Key Decision-Level Dependencies (`D2-DEP-xx`) & Risks (`D2-RSK-xx`):** Including security, privacy, compliance, and AI-specific risks (hallucination, bias, drift, prompt injection, data leakage) with Likelihood, Impact, Mitigation, Trigger, Owner, and human-oversight boundary.
- **Stress-Test & Reversal Triggers Table (`D2-TRG-01…` — "What Would Change Our Mind"):** Must test **all 4 standard executive/jury stress scenarios** plus **2–3 case-specific failure/exception triggers**:
  1. *Volume increases significantly (e.g., 3–5×)*
  2. *A proposed technology or AI capability is unavailable in Phase 1*
  3. *AI cannot receive identifiable or sensitive information*
  4. *Delivery timeline is compressed (e.g., reduced by 30–50%)*
  5. *2–3 case-specific edge-case / exception / threshold failures*
  Columns: `Trigger ID | Scenario / Threshold | Does D2-DEC-01 Still Hold? | First Adaptation / Fallback | When to Switch to Alternative Option`.

#### Section 8: [Conclusion-Led Headline — Executive Ask & Next Steps to D3]
- **Decision & Approval Ask** (explicit confirmation requested).
- **Concrete Next Steps Table:** `Action | Owner | Target Stage / Timing | Output` (including handoff to D3 design and top 1–2 highest-risk assumptions recommended to test in D4).

---

#### APPENDICES

- **Appendix A: Upstream-to-Current Consistency & Traceability Matrix (D1 → D2)**
  - Map every D1 `PP-xx`, `CON-xx`, `SM-xx`, `STK-xx`, `A-xx`, `DEP-xx`, `RSK-xx` to where D2 honours it.
  - **Material Changes from D1 Check:** Explicitly state either "No accepted D1 facts, constraints, or assumptions were altered" OR list every change with `D1 Original | D2 Revised | Rationale | Approval / Re-Check Flag`.
  - **Prior-Gate Approval Record:** State `Verified` (if score/PDF cited in input) or `Unverified — prior D1 QA report not attached (affects progression verification only, not D2 substance)`.
- **Appendix B: Full Scoring & Value Calculation Trail, Assumptions & Open Questions**
  - Show step-by-step arithmetic verification for the weighted scoring matrix (plus a quick sensitivity check: e.g., what happens if the top-weighted criterion drops by 10%?).
  - Table of new/updated D2 assumptions (`A-xx`) and open questions (`OQ-xx`) with impact if wrong, owner, and target validation stage.
- **Appendix C: Sceptical CxO Issue Tree (6–8 Non-Overlapping D2 Questions)**
  - Columns: `Issue ID | Sceptical Executive Question | Stage Owner (D2 / D3 / D5) | Specific Evidence-Backed Answer or Deferral Note | Exact Location in D2`.
- **Appendix D: Mandatory Staged Requirement Traceability Matrix (R-01, R-02, …)**
  - Cover the **full case** (compound requirements split) + every **Section 7 D2** inclusion ("What to include" and "What done looks like").
  - Columns: `Req ID | Source / Exact Expected Content | Priority (Critical / Essential / Supporting) | Primary Stage Owner | Status at D2 (Satisfied upstream / Due now / Due later / Justified N/A) | Deferral or N/A Rationale | Exact Evidence Location (D1 or D2) | Coverage`.
  - **Do NOT add D1-only requirements into the D2 Due-now denominator.** Report exact numerators and denominators for `Due now Total`, `Due now Critical`, and `Due now Essential` (all must be 100% Complete!), plus separate counts for `Satisfied upstream` and `Due later`.
- **Appendix E: Reusable ID Anchor Sheet for D3–D5 & Glossary**
  - Canonical IDs (`D2-DEC-xx`, `SD-xx`, `CR-xx`, `D2-DEP-xx`, `D2-RSK-xx`, `D2-TRG-xx`) + definitions of any new acronyms/terms.

---

### SILENT PRE-OUTPUT SELF-AUDIT (PERFORM BEFORE RESPONDING — DO NOT PRINT)
- [ ] All 14 gates (G1–G14) pass; EQI ≥ 80 (no dim < 3/5); 100% Due-now Critical & Essential coverage.
- [ ] Every sub-decision in the case's Key Decision is explicitly answered.
- [ ] Every option is fairly represented (no strawmen); chosen option's downsides and rejected options' win-conditions are candid.
- [ ] Weights sum to 100%; every weighted score (`Weight × Rating / 5`) and total is mathematically exact.
- [ ] Zero contradictions with D1; zero placeholders (`TBD`/`TODO`/`[...]`); every Mermaid diagram has a title, legend, takeaway, and Plain-Text Diagram Summary.

---

### INPUTS (ATTACH THIS WEEK'S WORKBOOK / USE CASE + ACCEPTED D1, THEN FILL IN BELOW)

- **Attached Use-Case / Workbook File:** [Attached — e.g., AI_Friday_Workbook.html / .pdf] *(Read the full selected case AND Section 7's exact D2 requirement directly from this attachment. Ignore all other cases if the workbook contains multiple.)*
- **Selected Case Letter, Domain & Title:** [e.g., Case A — Domain: Exact Title]
- **Team Name:** Team12
- **Date:** 18 Dec 2026
- **D1 Quality Gate Status (e.g., "D1 PASSED — 93.4/100, CUSTOMER-READY, PDF saved" or "Not yet recorded"):** [Enter status]
- **Accepted D1 Deliverable:** [Attached as file (e.g., D1*html) — OR paste full final D1 text below]
- **Optional — Extra / Overriding D2 Requirement or Team Preference / Notes (write "None" if none):** [None]
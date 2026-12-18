# Use Case 6: General Insurance · Motor Fleet — Motor Fleet Renewal & Risk Intervention Intelligence

Extracted from `AI_Fridays_S3_Challenge_Workbook_18 Dec 2026 SIRUSERI v2_5890.html`.

**ID:** `fleet-insurance`  
**Tags:** Commercial motor, Underwriting renewal, Fleet risk, Loss prevention

> Turn fragmented fleet, incident and claims evidence into fair renewal explanations and actionable loss-prevention choices.

## Situation

A general insurer renews commercial motor-fleet policies for transport and delivery businesses. A simulated book contains 130 fleet customers and approximately 8,000 insured vehicles. At renewal, 21% of vehicle schedules contain missing or inconsistent registration, usage or garaging information; 14% of incident records disagree across claim notes, repair invoices and voluntary telematics summaries. Some loss patterns reflect routes, vehicle age or exposure changes rather than driver behaviour. A large customer may have added vehicles mid-term, changed depots and introduced a driver-safety programme, but the renewal file does not connect these facts to the proposed terms. Underwriters need a defensible risk picture, a clear explanation of material changes and practical interventions that a fleet manager can validate. All figures are illustrative.

## Key Problems

- **Vehicle schedules, endorsements and actual fleet usage differ:** Exposure and coverage may be assessed using an out-of-date vehicle population.
- **Claim records, repair descriptions and incident reports use inconsistent labels:** Repeated events and distinct incidents can be confused, distorting loss experience.
- **Telematics signals are incomplete, voluntary or affected by route conditions:** Simple risk scores may unfairly attribute a pattern to an individual driver.
- **Premium movement is presented without an evidence-based explanation:** Fleet customers struggle to understand which changes are attributable to exposure, loss or terms.
- **Safety interventions are proposed without comparing feasible alternatives:** A costly technology programme may be preferred over targeted process or training changes.
- **Renewal recommendations and approvals are spread across teams:** Underwriting rationale, exceptions and customer commitments are hard to reconstruct.

## Core Requirement

Design a transparent fleet-renewal decision-support journey that reconciles the insured vehicle population, separates incident frequency from severity and exposure, highlights uncertain or biased inputs, and compares practical risk-reduction interventions. It should produce an explainable underwriting review pack and a customer-facing renewal narrative without automatically determining premium, coverage or individual driver fault.

## Key Decision / Options to Compare

Choose a first pilot between a fleet-data and loss-history reconciliation workbench, an explainable renewal scenario comparator, or a risk-intervention recommendation and tracking experience. Compare fairness, evidentiary confidence, data minimisation, operational effort, customer usefulness and how the solution handles a fleet with incomplete telematics and mid-term vehicle changes.

## Success Metrics

- Reconcile vehicle additions, removals and policy-effective dates in a synthetic renewal sample.
- Distinguish exposure-adjusted risk changes from incomplete or duplicated incident records.
- Explain material renewal drivers with traceable evidence and clearly labelled uncertainty.
- Compare at least two loss-prevention interventions using measurable expected outcomes and assumptions.
- Show that underwriting terms, premium decisions and any customer-specific action require authorised human review.

## How AI Can Help

LLMs could normalise synthetic incident descriptions, summarise repair and claim histories, flag conflicting vehicle details, draft evidence-linked renewal explanations and suggest alternative risk-prevention experiments. Statistical or rules-based methods can calculate exposure-adjusted indicators; generative text must not be treated as a rating engine or used to make unsupported judgements about drivers.

## Human Ownership & Governance

Commercial motor underwriters, claims analysts, fleet-risk engineers and account managers validate the data, review fairness and policy terms, approve renewal decisions and agree risk-prevention actions with customers.

---

## Deliverable Instructions (`D1` → `D5`)

Submit five integrated deliverables for this use case. Develop each deliverable to the level of detail needed to support a comprehensive, coherent, and defendable solution.

### General Rules & Progression

- **Mandatory Sequence:** `D1 → D2 → D3 → D4 → D5`. Complete and quality-certify each gated deliverable (`D1`, `D2`, `D3`, `D5`) before moving to the next (`D4` is exempt from formal AI quality certification, but must be completed and demonstrated before `D5`).
- **Deliverable Format (Flexible):** `D1`–`D5` may be submitted as slides, documents, spreadsheets, diagrams, HTML pages, web applications, prototypes, links, or other formats suitable for the work. **PDF is not mandatory for any deliverable.**
- **Quality-Report PDFs:** Only the separate quality-evaluation checklist/reports for **`D1`, `D2`, `D3`, and `D5`** must be saved as **PDFs** for jury review immediately after each passes its gate.
- **Prompt Evidence:** Record and save every AI prompt used (including follow-up prompts and refinements) as part of your team's working evidence.
- **Standard Evaluation Prompt (for `D1`, `D2`, `D3`, `D5`):**
  > `"Evaluate the attached deliverable strictly using the attached Deliverable_Quality_Evaluation_Instructions V3.md file."`
  *(You may refine this prompt for better evaluation output while continuing to follow the evaluation instructions.)*
- **Refinement Loop:** Use findings from the evaluation with a **different approved AI model** to refine the deliverable toward desired quality (verify all changes yourself; do not accept unsupported claims or fabricated evidence), then re-evaluate until all tollgates pass, overall score is `>= 90/100`, and `"CUSTOMER-READY"` is explicitly certified.

### D1. Problem & success snapshot

- **Sequence:** 1st in sequence (`D1 → D2 → D3 → D4 → D5`). Finish and formally quality-certify **D1** before beginning **D2**.
- **What to Include:** Problem statement, business context, stakeholders, key constraints, assumptions and success measures.
- **What "Done" Looks Like:** The problem, context, assumptions and definition of success are clear enough to anchor the rest of the solution.
- **Incremental Upload Set:** Upload: `D1` + full selected use case + `D1` additional context + `Deliverable_Quality_Evaluation_Instructions V3.md`.
- **Gate Criteria:** Verify `D1` is complete, passes all quality tollgates, achieves `>= 90/100`, and is explicitly certified `"CUSTOMER-READY"`.
- **Output:** Save the completed quality checklist/evaluation report as a **PDF** showing tollgate pass/fail results, overall score (`>= 90/100`), `"CUSTOMER-READY"` status, findings, and corrective actions taken.

### D2. Architecture options & decision

- **Sequence:** 2nd in sequence (`D1 → D2 → D3 → D4 → D5`). Start only after **D1** is certified; certify **D2** before beginning **D3**.
- **What to Include:** Two or more credible options, comparison across relevant decision criteria and trade-offs, the preferred option, rationale and implications.
- **What "Done" Looks Like:** The decision is well supported, alternatives are fairly represented and the consequences of the selected option are explicit.
- **Incremental Upload Set:** Upload: `D1` (accepted context) + `D2` (under review) + full selected use case + `D2` additional context + `Deliverable_Quality_Evaluation_Instructions V3.md`.
- **Gate Criteria:** Score `D2` only (using `D1` as accepted context); verify agreement with `D1`, pass all quality tollgates, achieve `>= 90/100`, and obtain `"CUSTOMER-READY"` certification.
- **Output:** Save the completed quality checklist/evaluation report as a **PDF** showing tollgate pass/fail results, overall score (`>= 90/100`), `"CUSTOMER-READY"` status, findings, and corrective actions taken.

### D3. Future-state solution & workflow

- **Sequence:** 3rd in sequence (`D1 → D2 → D3 → D4 → D5`). Start only after **D2** is certified; certify **D3** before beginning **D4**.
- **What to Include:** A simple picture or flowchart of how the improved process will work: key steps, people/teams involved, where AI helps, information needed, decisions and approvals, and safeguards. Use boxes and arrows, a table, or a slide. Technical components and integrations are optional for teams comfortable with them.
- **What "Done" Looks Like:** A non-technical audience can follow the proposed future workflow, see how it improves today’s process, understand where people check or approve AI outputs, and see that it matches the D2 choice. No coding or formal architecture notation is required.
- **Incremental Upload Set:** Upload: `D1` + `D2` (accepted context) + `D3` (under review) + full selected use case + `D3` additional context + `Deliverable_Quality_Evaluation_Instructions V3.md`.
- **Gate Criteria:** Score `D3` only (using `D1`–`D2` as accepted context); verify alignment with earlier decisions, pass all quality tollgates, achieve `>= 90/100`, and obtain `"CUSTOMER-READY"` certification.
- **Output:** Save the completed quality checklist/evaluation report as a **PDF** showing tollgate pass/fail results, overall score (`>= 90/100`), `"CUSTOMER-READY"` status, findings, and corrective actions taken.

### D4. POC / validation

- **Sequence:** 4th in sequence (`D1 → D2 → D3 → D4 → D5`). Start after **D3** is certified; complete **D4** before moving to **D5**.
- **What to Include:** Prototype, experiment, mock-up, technical spike or other evidence chosen by the team. Explain what was tested, how it was tested, the result and what was learned.
- **What "Done" Looks Like:** The evidence addresses meaningful solution or architecture questions and clearly distinguishes what has been validated from what remains an assumption.
- **POC / Validation Guidance:**
  - *Guiding question:* "What part of our proposed solution would benefit most from evidence before we recommend it?"
  - Select the prototype, workflow, integration experiment, AI capability test, architecture spike, mock-up, or other evidence that best validates the proposed solution.
  - **Time-box:** Aim for roughly **60–75 minutes** of build / experiment effort.
  - **Capture learning:** State what was tested, how it was tested, the result, what was learned, and what remains unproven.
- **Quality Evaluation:** Exempt from formal AI quality evaluation. No formal AI quality score, tollgate pass, `"CUSTOMER-READY"` certification, or separate quality-report PDF is required. Must still be completed and demonstrated for the jury.

### D5. Delivery & risk plan

- **Sequence:** 5th in sequence (`D1 → D2 → D3 → D4 → D5`). Complete after **D4** is built/validated.
- **What to Include:** Phased roadmap, dependencies, delivery considerations, risks and mitigations, plus an explanation of where AI helped the team and where human judgement changed the outcome.
- **What "Done" Looks Like:** The delivery path is realistic, dependencies and risks are addressed, and the team can explain how AI influenced the work.
- **Incremental Upload Set:** Upload: `D1` + `D2` + `D3` (accepted context) + `D5` (under review) + full selected use case + `D5` additional context + `Deliverable_Quality_Evaluation_Instructions V3.md`. (`D4` may be shared as optional supporting evidence, but is not required in the `D5` upload set and is never scored separately.)
- **Gate Criteria:** Score `D5` only (using `D1`–`D3` as accepted context); verify the plan matches earlier decisions, pass all quality tollgates, achieve `>= 90/100`, and obtain `"CUSTOMER-READY"` certification.
- **Output:** Save the completed quality checklist/evaluation report as a **PDF** showing tollgate pass/fail results, overall score (`>= 90/100`), `"CUSTOMER-READY"` status, findings, and corrective actions taken.

### Final Submission & Jury Checklist

- Submit all five connected deliverables (`D1`–`D5`) as a coherent solution pack in whatever file formats or links best communicate the work, plus any `D4` POC file/link or supporting evidence needed for the demo.
- Present the **four final quality-checklist/evaluation PDFs** (`D1`, `D2`, `D3`, and `D5`) alongside a concise quality-status summary.
- Include the level of business and technical detail needed to support the recommendation, using multiple architecture views where helpful.
- Show where AI accelerated the work and where human judgement refined or overruled AI output.

### Evaluation Criteria (100 Marks)

| Evaluation Dimension | Proposed Weight |
| --- | --- |
| AI fluency, effective AI usage and experimentation | 35% |
| Business problem understanding and customer relevance | 15% |
| Solution options, reasoning and trade-offs | 20% |
| Proposed solution, workflow or architecture | 15% |
| AI-assisted validation, learning and productivity impact | 10% |
| Final presentation and jury interaction | 5% |

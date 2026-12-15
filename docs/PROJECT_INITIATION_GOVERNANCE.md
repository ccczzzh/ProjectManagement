# PROJECT INITIATION GOVERNANCE
## Project Intake, Business Justification and Authorization

**Framework Version:** 2.0  
**Document Type:** Enterprise Governance Standard  
**Status:** Proposed — Pending Owner Approval  
**Parent Standard:** MASTER PROJECT MANAGEMENT FRAMEWORK.md  
**Applies To:** Software, IT, AI/ML, Data and Digital Technology Projects

---

## 1. Purpose

This standard defines the minimum governance required to identify, assess, authorize, defer or reject a proposed project before significant delivery commitments are made.

It ensures that each project has a clear purpose, accountable ownership, an assessable business case, an initial scope boundary, proportionate feasibility and risk assessment, and an explicit authorization decision.

This standard governs project initiation only. Detailed scope definition, scheduling, costing, quality planning, risk treatment and resource planning remain governed by their respective specialist standards and the integrated planning process.

## 2. Governing Rules

1. No project shall be represented as formally authorized until the designated approval authority has recorded an approval.
2. An idea, request, backlog item, proof of concept or technical experiment is not automatically an approved project.
3. Approval to investigate or prepare a proposal does not authorize full delivery, production deployment or expenditure beyond the approved investigation limits.
4. The Project Owner must be identifiable before formal initiation approval.
5. The project must have an intended outcome and a reason to exist that can be evaluated.
6. Material assumptions, constraints, dependencies and uncertainties must be visible.
7. Initiation effort shall be proportionate to expected value, complexity, risk and potential impact.
8. Existing approved information and artifacts shall be reused where suitable; duplicate business cases and registers shall not be created without need.
9. Legal, regulatory, security, privacy, safety and contractual obligations cannot be waived through project initiation approval.
10. A project shall not proceed where a critical unresolved issue makes the proposed activity unlawful, unsafe or otherwise prohibited.

## 3. Initiation Roles

| Role | Initiation responsibility |
|---|---|
| Requestor / Business Lead | Describes the need, expected outcome, urgency and originating stakeholder |
| Sponsor | Confirms strategic alignment and supports organizational commitment |
| Project Owner | Accountable for the project decision, objectives, material commitments and acceptance |
| Project Manager | Coordinates intake, assessment, proposal completeness and decision records |
| Technical Lead / Architect | Assesses technical feasibility, architecture implications and major dependencies |
| Security / Privacy / Compliance Reviewer | Identifies applicable obligations and material control concerns |
| Finance / Procurement / Legal | Provides specialist input when financial, contractual or procurement exposure warrants it |
| Operations Owner | Assesses operational ownership, support and service implications |
| Independent Reviewer | Provides independent challenge where required by risk, policy or governance |

Roles may be combined where proportionate, except where mandatory independence, professional authority or segregation-of-duties requirements apply.

## 4. Initiation Workflow

### Step 1 — Idea or Request Registration

The Requestor records the proposed initiative using the minimum intake information in Section 5.

The Project Manager or designated intake coordinator checks whether the request is sufficiently clear to assess.

Possible intake outcomes:

- **ACCEPTED_FOR_ASSESSMENT** — sufficient information exists to assess.
- **MORE_INFORMATION_REQUIRED** — material information is missing.
- **DUPLICATE_OR_EXISTING_WORK** — an existing project, product or workstream already addresses the need.
- **OUT_OF_SCOPE** — the request is outside the organization's remit or this framework.
- **REJECTED_AT_INTAKE** — the request is unsuitable for further assessment, with a recorded reason.

Intake acceptance is not project authorization.

### Step 2 — Initial Classification and Triage

Classify the proposal sufficiently to determine the assessment effort and approval route.

Consider:

- Business criticality and expected value.
- Technical complexity and novelty.
- Estimated financial exposure.
- Data sensitivity and processing.
- Security and privacy exposure.
- Regulatory or contractual obligations.
- AI/ML involvement and model impact, where applicable.
- Production, service availability and operational impact.
- External vendors and third-party dependencies.
- Delivery uncertainty and reversibility.

The classification is an assessment aid, not a substitute for specialist risk assessment or mandatory organizational classification schemes.

### Step 3 — Initial Feasibility and Options Assessment

Assess whether the proposal is reasonably achievable and whether it is preferable to available alternatives.

Consider, as applicable:

- Business and strategic fit.
- Technical feasibility and architecture fit.
- Delivery capacity and specialist skills.
- Data availability, rights, quality and provenance.
- Security, privacy and compliance feasibility.
- Integration and migration constraints.
- Operational support and lifecycle cost.
- Vendor, licensing and procurement constraints.
- Key assumptions and external dependencies.
- Build, buy, reuse, defer or do-nothing options.

The assessment may be high-level at initiation. Unknowns must be recorded rather than presented as confirmed facts.

### Step 4 — Business Justification

Prepare a proportionate business justification that identifies:

- The problem, opportunity or obligation.
- Intended outcomes and measurable benefits where practicable.
- Strategic or regulatory alignment.
- Main solution options considered.
- Indicative costs and resource needs.
- Expected delivery timescale or urgency.
- Major risks and uncertainties.
- Consequences of not proceeding.
- Proposed success measures and benefits owner.

Financial forecasts and benefits estimates must state material assumptions and uncertainty. Unsupported precision must not be presented as certainty.

### Step 5 — Initial Project Definition

Define enough information for an informed authorization decision.

Minimum definition:

- Proposed project name and unique identifier, if used.
- Business problem and intended outcome.
- Objectives and initial success measures.
- High-level deliverables.
- Initial in-scope and out-of-scope boundaries.
- Key stakeholders and affected users.
- Proposed Sponsor, Owner and Project Manager.
- Indicative delivery approach and lifecycle.
- Major milestones or time constraints, if known.
- Indicative budget and resource envelope, if known.
- Initial risks, issues, assumptions and dependencies.
- Known security, privacy, AI, data, regulatory and operational considerations.
- Known constraints and exclusions.
- Proposed next decision or investigation.

This is an initiation definition, not a substitute for approved detailed baselines.

### Step 6 — Review and Challenge

The Project Manager coordinates a completeness review.

Specialist reviews shall be obtained where the proposal creates material technical, security, privacy, legal, regulatory, financial, procurement, data, AI or operational exposure.

Reviewers must distinguish:

- Confirmed facts.
- Assumptions.
- Estimates.
- Unresolved questions.
- Recommendations.
- Mandatory conditions.

A reviewer may identify a blocker or recommend further work but may not assume approval authority that has not been delegated.

### Step 7 — Authorization Decision

The designated approval authority reviews the proposal and records one of the decisions in Section 7.

No implied, verbal-only or inferred approval shall be treated as formal authorization where the applicable governance process requires a recorded decision.

## 5. Minimum Initiation Information

The following is the default minimum intake record. A lightweight project may combine fields in one concise document.

| Field | Required content |
|---|---|
| Project title | Clear proposed name |
| Requestor | Person or role originating the request |
| Business need | Problem, opportunity or obligation |
| Intended outcome | What should be different if successful |
| Strategic alignment | Relevant organizational objective or obligation |
| Proposed Owner | Accountable decision-maker |
| Proposed Sponsor | If applicable |
| Proposed Project Manager | If known |
| High-level scope | Main deliverables and boundaries |
| Intended users / stakeholders | Groups affected or involved |
| Indicative value | Expected benefit, avoided cost, compliance or service outcome |
| Indicative effort / cost | Estimate or explicitly unknown |
| Target timing | Required date or urgency, with rationale |
| Technical context | Existing systems, platforms and constraints |
| Data / AI context | Data use and AI/ML involvement, where applicable |
| Security / privacy / compliance | Known obligations or review needs |
| Operational impact | Production, support and service implications |
| Key risks and dependencies | Material uncertainties and external reliance |
| Options considered | Including reuse, defer or do nothing where relevant |
| Requested decision | What authorization or next step is sought |

Missing information may be accepted for an early investigation if the missing items are explicitly recorded, have an owner and do not prevent safe and lawful assessment.

## 6. Investigation and Discovery Authorization

Where uncertainty is too high for full project approval, the Owner may authorize a bounded investigation, discovery phase, feasibility study or proof of concept.

The authorization must define:

- The specific questions to be answered.
- Permitted activities and prohibited activities.
- Time and cost limits.
- Named accountable lead.
- Permitted systems, environments and data.
- Security, privacy and access restrictions.
- Required outputs and evidence.
- Stop conditions.
- Expiry or review date.
- The authority for the next decision.

A discovery or proof-of-concept approval does not authorize production use, unrestricted data access, external commitments or full implementation unless expressly included.

Use synthetic or appropriately minimized data where practical. Any access to real personal, confidential or regulated data requires the applicable authorization and controls.

## 7. Authorization Decisions

The approval authority shall record one of the following outcomes.

| Decision | Meaning | Permitted next step |
|---|---|---|
| APPROVED | Project is authorized within recorded limits | Proceed to detailed planning |
| APPROVED_WITH_CONDITIONS | Project is authorized subject to explicit conditions | Proceed only within the approved conditions |
| DISCOVERY_AUTHORIZED | Limited investigation is authorized | Perform only the approved investigation |
| DEFERRED | Decision is postponed | No delivery commitment; revisit on stated trigger/date |
| RETURNED_FOR_REVISION | Proposal needs material revision | Revise and resubmit |
| REJECTED | Proposal is not authorized | Do not proceed as a project |
| BLOCKED | A material unresolved issue prevents authorization | Resolve blocker and seek a new decision |

An approval record shall identify the decision-maker, date, proposal version, decision, approved limits, conditions, unresolved matters and next review point.

Approval with conditions must make the conditions testable and assign an accountable owner and due point. A condition that is a prerequisite to safe or lawful work must be satisfied before that work begins.

## 8. Approval Authority and Delegation

The Project Owner or formally designated governance authority approves project initiation within its delegated mandate.

The Sponsor may recommend or endorse a proposal but does not automatically replace the Owner's approval authority.

Specialist reviewers provide decisions within their own formally delegated domains. For example, a security approval does not imply business approval, and project authorization does not imply production release authorization.

Delegation must be explicit, bounded and recorded. It should identify:

- Delegated role or individual.
- Decision types covered.
- Financial, scope or risk limits, if any.
- Effective period.
- Matters excluded from delegation.
- Escalation route.

Where the approval authority is unclear or conflicting, the proposal remains **PENDING_APPROVAL** and shall not be treated as authorized.

## 9. Mandatory Initiation Hold Conditions

Do not authorize the affected activity while any of the following remains unresolved:

- No accountable Project Owner or approval authority can be identified.
- The proposed activity appears unlawful or prohibited.
- Required legal, regulatory, safety or contractual authorization is absent.
- Material security or privacy exposure has no acceptable treatment or authorized disposition.
- Required data rights, access rights or usage permissions are absent.
- A critical technical or operational dependency makes the proposal infeasible.
- Funding or resource commitment exceeds the authority available.
- The proposal relies on materially misleading, fabricated or unverifiable information.
- A conflict of interest invalidates a required approval or independent review.

A hold must state the affected activity, reason, evidence, accountable resolution owner and conditions for reconsideration. A hold on one activity does not automatically prohibit unrelated, separately authorized work.

## 10. Transition to Project Planning

After initiation approval, the Project Manager coordinates transition into detailed planning.

The transition should confirm:

- Approved Project Charter and authorization record.
- Named Owner, Sponsor and Project Manager.
- Approved objectives and initial scope boundaries.
- Approved budget, resource or investigation limits.
- Conditions and outstanding actions.
- Initial stakeholder and dependency information.
- Initial risk and issue records.
- Required specialist reviews.
- Planning deliverables and target gate.
- Applicable tailoring decisions.

The detailed planning process shall establish integrated scope, schedule, cost, quality, risk, resource, technical, communication and operational plans as applicable.

Initiation approval alone does not establish detailed delivery baselines.

## 11. Changes After Initiation

Changes to approved objectives, scope boundaries, funding limits, material assumptions or authorization conditions shall be assessed through the applicable change-control process.

A material change may require re-authorization or return to an earlier governance gate.

The Project Manager shall not silently reinterpret an initiation approval to accommodate a materially different project.

## 12. Records and Traceability

Maintain a proportionate initiation record containing:

- Original request and requestor.
- Intake and triage outcome.
- Business justification and options assessment.
- Initial project definition.
- Specialist review records.
- Key assumptions and unresolved matters.
- Decision and approval evidence.
- Conditions and assigned actions.
- Approved authorization limits.
- Transition to planning.

Records shall identify the proposal version assessed. Later revisions must not overwrite or obscure the version on which an earlier decision was based.

Sensitive business, personal, security or commercially confidential information shall be stored and shared using approved access controls.

## 13. Initiation Completion Criteria

Initiation is complete only when:

1. The business need and intended outcome are sufficiently clear.
2. A Project Owner and approval authority are identified.
3. The proposal has an appropriate initial scope boundary.
4. Feasibility, options, assumptions and major dependencies have been considered.
5. Material risks and mandatory obligations have been identified.
6. Required specialist reviews have been completed or explicitly made conditions.
7. The authorization decision and limits are recorded.
8. Conditions and outstanding actions have accountable owners.
9. The transition to planning is defined.
10. No mandatory hold condition remains for the activity being authorized.

## 14. Relationship With Other Standards

This document operates under the MASTER PROJECT MANAGEMENT FRAMEWORK.

It does not replace:

- Scope Management for detailed scope definition and control.
- Schedule Management for detailed schedule planning and control.
- Cost Management for estimates, budgets and financial control.
- Quality Management for acceptance criteria and verification.
- Risk Management for detailed risk identification, analysis and treatment.
- Resource Management for capacity, allocation and responsibility.
- Future specialist standards for technical delivery, architecture, security, privacy, data, AI/ML, DevOps, procurement and operations.

Where an initiation issue requires detailed specialist treatment, the Project Manager shall refer it to the applicable standard rather than duplicating its process here.

## 15. Document Approval

**Document Owner:** ProjectManagement Framework Owner  
**Approval Authority:** Designated Project / Framework Owner  
**Document Status:** Proposed — Pending Owner Approval  
**Version:** 2.0

This standard becomes effective only after formal approval and publication through the repository's controlled document process.

---

**End of Document**

# MASTER PROJECT MANAGEMENT FRAMEWORK
## Enterprise Software, IT and AI Project Management

**Framework Version:** 2.0  
**Document Type:** Enterprise Master Governance Standard  
**Status:** Proposed — Pending Owner Approval  
**Applies To:** Software Development, IT, AI/ML, Digital Transformation and Technology Projects

---

## 1. Purpose

This document establishes the overarching Project Management Framework for projects managed under the ProjectManagement repository.

It defines the common governance model, management principles, decision-making authority, project lifecycle, control structure, documentation requirements and acceptance expectations.

The framework is designed primarily for software development, IT infrastructure and platform, Artificial Intelligence and Machine Learning, data engineering, digital transformation, technology integration, migration and modernization projects. It may also be applied to other project types through controlled tailoring.

This document is the highest-level project management standard in the repository. All subordinate management documents, project procedures, templates and project-specific plans shall remain consistent with it.

## 2. Framework Architecture

The framework uses five management layers.

### Layer 1 — Enterprise Governance

Defines project ownership and sponsorship; governance authority and accountability; project initiation and approval; decision rights and escalation; stage gates and mandatory approvals; and document control and governance records.

### Layer 2 — Integrated Project Management

Coordinates Scope, Schedule, Cost, Quality, Risk and Resource Management, together with Stakeholder Management, Communication Management, Issue and Dependency Management and Integrated Change Control.

The six existing core management documents remain the authoritative sources for their respective management disciplines.

### Layer 3 — Technical Project Management

Defines project-specific technical governance, including software delivery and SDLC; architecture and technical decisions; security, privacy and compliance; data governance; AI/ML governance; and DevOps, release and operational readiness.

### Layer 4 — Project Operations

Coordinates procurement and vendor management; configuration and change management; deployment and operational handover; benefits realization; project closure; and portfolio coordination where applicable.

### Layer 5 — Evidence and Audit

Ensures decisions are traceable; approvals are attributable; baselines and changes are recorded; verification results are reproducible where practical; acceptance is supported by evidence; and historical records remain distinguishable from current project status.

## 3. Governing Principles

All projects shall follow these principles.

1. **Owner accountability:** The designated Project Owner retains final accountability for project objectives, business priorities, approved scope, material commitments and acceptance. Delegation of work does not automatically transfer final accountability.
2. **Clear decision authority:** Every material decision must have an identifiable decision owner. Project Managers coordinate decisions but shall not make technical, security, financial or compliance decisions outside delegated authority.
3. **Evidence-based management:** Project status, completion, approval and acceptance must be supported by appropriate evidence. Claims such as "done", "tested", "secure", "approved" or "ready for release" are not evidence by themselves.
4. **Integrated management:** Scope, schedule, cost, quality, risk and resources are interconnected constraints. A change in one area must be assessed for material effects on other areas.
5. **Independent verification:** Where independent verification is required, the checker must be sufficiently independent from the work being verified. A person shall not approve their own work as an independent check unless an explicitly approved and documented exception is permitted by applicable governance rules.
6. **Security, privacy and compliance:** Applicable obligations must be addressed throughout the lifecycle and shall not be bypassed merely to meet schedule or cost targets.
7. **Proportionate governance:** Controls shall be proportionate to project size, complexity, risk and potential impact. Enterprise governance does not require unnecessary meetings, duplicated reports, redundant approvals or repeated tests.
8. **Reuse before recreation:** Existing approved standards, templates, tools, evidence and verification results should be reused where applicable and sufficiently current. Reuse must not conceal material differences or replace required fresh verification.
9. **Controlled change:** Approved baselines and material commitments must not be silently changed. Changes must follow applicable approval and recordkeeping requirements.
10. **Completion first:** Prioritize achieving and verifying approved objectives before introducing work that does not materially contribute to them.
11. **No unnecessary governance:** Do not introduce a committee, approval layer, report, workflow, test or governance artifact unless it addresses an identifiable project need, risk, obligation or control gap.

## 4. Roles and Responsibilities

Each project shall identify the roles required for its governance and delivery. Roles may be combined in small or low-risk projects where conflicts of interest and independence requirements are not compromised.

### 4.1 Project Sponsor

The Sponsor provides strategic direction and business sponsorship; confirms business justification; supports funding and organizational commitments; resolves escalated matters within Sponsor authority; and supports decisions concerning continuation, suspension or termination.

### 4.2 Project Owner

The Owner owns project objectives and intended outcomes; approves initiation and material scope changes; approves material budget and resource commitments; retains final project-level decision authority unless formally delegated; accepts or rejects deliverables; and authorizes closure or termination.

### 4.3 Project Manager

The Project Manager maintains the integrated project plan; coordinates scope, schedule, cost, quality, risk and resources; maintains status and reporting; coordinates stakeholders and dependencies; tracks decisions, actions, issues and changes; prepares stage-gate evidence; and coordinates closure.

The Project Manager does not replace technical specialists, security reviewers, compliance authorities or the Project Owner.

### 4.4 Technical Lead / Architect

The Technical Lead or Architect owns or coordinates technical design; evaluates feasibility and architecture; maintains technical decisions and records; identifies technical dependencies and constraints; coordinates technical quality and delivery readiness; and escalates significant technical risks.

### 4.5 Designer / Developer / Delivery Team

The delivery team implements approved requirements; maintains implementation records; performs assigned developer-level verification; documents limitations and known defects; and produces deliverables in accordance with approved standards.

### 4.6 Independent Checker

The Independent Checker performs assigned independent verification; reviews evidence against defined acceptance criteria; records findings and limitations; identifies unsupported completion or acceptance claims; and does not silently modify the work being independently reviewed.

### 4.7 Security / Privacy / Compliance Reviewer

Where applicable, this reviewer evaluates relevant controls and obligations; identifies unacceptable exposure or control gaps; records findings and required remediation; and provides approval or escalation within formally delegated authority.

### 4.8 Operations Owner

The Operations Owner confirms operational readiness; reviews deployment and support arrangements; confirms monitoring, backup, recovery and incident arrangements where applicable; and accepts operational handover when authorized.

## 5. Decision Authority

Projects shall define decision authority before material delivery begins.

### Level 1 — Delegated Project Decisions

The Project Manager may make routine decisions within approved scope, budget, schedule, quality criteria and delegated authority, including routine coordination, task sequencing within approved constraints, administrative adjustments and non-material execution decisions.

### Level 2 — Technical Decisions

Technical decisions shall be made by the designated technical authority. Examples include architecture selection, implementation approach, technology compatibility, engineering trade-offs and technical debt treatment. Material decisions affecting project commitments must be escalated to the Owner.

### Level 3 — Owner Approval

Owner approval is required for material scope changes; baseline changes outside delegated tolerances; significant budget or resource changes; acceptance of material residual business risk; changes to approved objectives; and major delivery strategy changes.

### Level 4 — Mandatory Escalation

Mandatory escalation applies to material security or privacy incidents; suspected unlawful or non-compliant activity; unacceptable safety or operational exposure; unapproved production changes; critical dependency failures; significant evidence integrity concerns; material conflicts of interest; and situations where the project cannot safely or lawfully continue.

No lower-level role may override a mandatory escalation requirement without the appropriate authority and documented resolution.

## 6. Project Lifecycle and Stage Gates

All projects shall use a defined lifecycle. The following seven-stage model is the default. The Project Owner may approve a tailored lifecycle where omitted or combined gates do not remove mandatory controls.

### G0 — Initiation and Project Approval

Purpose: establish whether the project should proceed.

Minimum outputs: Project Charter; business justification or equivalent; initial objectives and scope; initial stakeholder identification; initial risk assessment; Project Owner and Project Manager designation; and initial delivery approach.

Gate decisions: **APPROVED**, **REJECTED**, **DEFERRED** or **RETURNED_FOR_REVISION**.

### G1 — Planning and Baseline Approval

Purpose: establish an approved integrated execution baseline.

Minimum outputs: scope baseline; schedule baseline; cost and resource baseline where applicable; quality and acceptance approach; risk and dependency records; stakeholder and communication approach; and initial technical delivery plan.

Gate decisions: **APPROVED**, **APPROVED_WITH_CONDITIONS**, **RETURNED_FOR_REVISION** or **BLOCKED**.

### G2 — Design Readiness

Purpose: confirm that the solution and delivery approach are sufficiently defined.

Applicable outputs include architecture and design decisions; technical feasibility assessment; security and privacy review; data design and governance assessment; AI/ML assessment where applicable; technical dependencies; test strategy; and operational considerations.

Gate decisions: **DESIGN_READY**, **DESIGN_READY_WITH_CONDITIONS**, **NOT_READY** or **BLOCKED**.

### G3 — Development Complete

Purpose: confirm that planned implementation work has reached agreed development completion criteria.

Applicable outputs include implementation records; code review evidence; build and integration results; developer verification results; known defects and limitations; and updated technical documentation.

Development completion does not constitute final acceptance.

### G4 — Verification and Acceptance

Purpose: determine whether deliverables meet approved requirements and acceptance criteria.

Applicable outputs include verification results; independent review evidence where required; defect and non-conformance records; security and compliance findings; acceptance recommendation; and outstanding limitations and residual risks.

Gate decisions: **ACCEPTED**, **ACCEPTED_WITH_CONDITIONS**, **REJECTED**, **BLOCKED** or **FRESH_VERIFICATION_REQUIRED**.

### G5 — Release Authorization

Purpose: confirm that the solution is authorized and ready for deployment or operational release.

Applicable outputs include release readiness assessment; deployment plan; rollback or recovery plan; operational support arrangements; security approval where required; monitoring and alerting arrangements; backup and recovery arrangements where applicable; and explicit release authorization.

Passing G4 does not automatically authorize production release.

### G6 — Closure and Handover

Purpose: confirm that project responsibilities and deliverables have been properly concluded.

Applicable outputs include final acceptance record; operational handover; outstanding action ownership; final cost and schedule status where applicable; lessons learned; benefits ownership; records archive; and closure approval.

A project is not **CLOSED** merely because development or testing has finished.

## 7. Integrated Management Requirements

Every project shall maintain an integrated management view.

- **Scope:** approved objectives, deliverables, exclusions and acceptance boundaries shall be identifiable. Detailed requirements remain governed by the Scope Management document.
- **Schedule:** activities, dependencies, milestones, critical constraints and schedule changes shall be controlled. Detailed requirements remain governed by the Schedule Management document.
- **Cost:** budget, expenditure, forecasts, financial commitments and cost changes shall be controlled. Detailed requirements remain governed by the Cost Management document.
- **Quality:** quality criteria, verification methods, non-conformance treatment and acceptance shall be defined. Detailed requirements remain governed by the Quality Management document.
- **Risk:** risks shall be identified, assessed, treated, monitored and escalated. Detailed requirements remain governed by the Risk Management document.
- **Resources:** roles, capacity, allocation, responsibility and resource conflicts shall be managed. Detailed requirements remain governed by the Resource Management document.
- **Integration:** the Project Manager coordinates interactions among these disciplines. Material changes must be assessed for cross-domain effects before approval.

## 8. Technical Governance Requirements

### 8.1 Software Delivery

Software projects shall define an appropriate Software Development Life Cycle (SDLC), addressing requirements and traceability; design and implementation; source control; code review; build and integration; automated and manual testing; defect management; release and deployment; and maintenance and support. Detailed processes belong in the Software Delivery Management standard.

### 8.2 Architecture and Technical Decisions

Material architecture decisions shall be documented, identifying decision context; alternatives; selected approach and rationale; known trade-offs; consequences and dependencies; decision owner; and review or replacement conditions. Decisions shall be revisited when material assumptions change.

### 8.3 Security, Privacy and Compliance

Applicable projects shall identify security, privacy and compliance obligations. Relevant controls may include identity and access management; authentication and authorization; secrets management; vulnerability management; threat modeling; secure development; data protection; security testing; software supply-chain security; incident response; and regulatory obligations.

Security and privacy acceptance must follow applicable review and approval requirements.

### 8.4 Data Governance

Projects involving material data processing shall define data ownership; classification; sources and provenance; access permissions; quality expectations; retention and deletion; transfer and sharing controls; and backup and recovery expectations.

### 8.5 AI and Machine Learning Governance

AI/ML projects shall apply additional governance proportionate to model impact and intended use. Where applicable, controls should address intended purpose and limitations; training and evaluation data provenance; model selection and versioning; evaluation methodology; performance and robustness; bias and fairness; explainability and transparency; human oversight; model security; deployment monitoring; drift detection; incident management; and rollback or retirement.

An AI-generated statement, prediction or recommendation shall not be treated as verified evidence solely because it was generated by an AI system.

### 8.6 DevOps and Operational Readiness

Projects involving deployment or production services shall address CI/CD controls; environment management; release authorization; deployment verification; rollback or recovery; monitoring and alerting; service ownership; incident response; backup and disaster recovery; and operational handover.

## 9. Integrated Change Control

All material changes to approved project baselines shall be controlled.

A change request should identify the change description; reason and expected benefit; originator; scope, schedule, cost, quality, risk and resource impacts; technical and security impacts; dependencies; required approvals; and implementation and verification requirements.

Changes are not approved until the authorized decision-maker has approved them.

Emergency changes may follow an expedited process where justified, but must retain appropriate authorization, traceability and retrospective review.

## 10. Evidence and Document Control

Project records shall be sufficiently complete to support governance, verification and audit.

As applicable, projects shall maintain a Project Charter; approved Project Plan; baseline records; requirements and acceptance criteria; risk, issue and dependency records; decision records; change records; technical decision records; review and verification evidence; approval records; release records; and handover and closure records.

Evidence should identify what was checked or decided; the relevant project or deliverable; version, baseline or commit where applicable; method; result; responsible person or role; limitations; and date or other reliable time reference.

Evidence must not be fabricated, retrospectively misrepresented or presented as stronger than it is.

Material artifacts shall have identifiable versions or equivalent revision references. Historical evidence must remain distinguishable from current approval status. A previous approval does not automatically approve a changed version.

Records shall be retained according to applicable organizational, contractual, legal and regulatory requirements. Sensitive information shall be protected through appropriate access controls.

## 11. Project Status and Reporting

Recommended status values:

| Status | Meaning |
|---|---|
| NOT_STARTED | Work has not started |
| PLANNING | Planning is underway |
| IN_PROGRESS | Approved work is underway |
| AT_RISK | A material threat to objectives exists |
| BLOCKED | Work cannot proceed due to an unresolved constraint |
| UNDER_REVIEW | Evidence or deliverables are being reviewed |
| PENDING_APPROVAL | A decision is awaiting authorized approval |
| COMPLETED | Defined delivery work has been completed |
| CLOSED | Formal closure has been approved |
| SUSPENDED | Project activity has been formally paused |
| CANCELLED | Project has been formally terminated |

Mandatory distinctions:

- COMPLETED is not equivalent to CLOSED.
- UNDER_REVIEW is not equivalent to ACCEPTED.
- PENDING_APPROVAL is not equivalent to APPROVED.
- A successful test is not equivalent to overall project acceptance.
- A release candidate is not equivalent to an authorized production release.

Status reporting shall be factual, timely and proportionate. Unsupported percentage-complete claims shall not substitute for verifiable progress.

## 12. Escalation and Exception Management

Escalate when a decision exceeds delegated authority; a baseline tolerance is exceeded; a critical dependency is unavailable; a material risk cannot be adequately treated; a security, privacy or compliance issue requires specialist authority; independent verification cannot be completed; required evidence is missing or unreliable; or project objectives can no longer be achieved within approved constraints.

Exceptions must identify the requirement affected; reason; risk introduced; compensating controls; approving authority; duration or review condition; and supporting evidence.

No exception may override a legal or regulatory obligation.

## 13. Project Tailoring

Tailoring shall consider project size; technical complexity; business criticality; security and privacy exposure; regulatory requirements; financial exposure; delivery model; stakeholder count; operational impact; and dependency complexity.

Tailoring may simplify meeting frequency, report frequency, documentation depth, approval routing, stage-gate combinations and tooling requirements.

Tailoring shall not remove mandatory legal, regulatory, contractual, security, privacy or independence controls. Material tailoring decisions and their justification shall be documented.

## 14. Performance and Governance Measures

Use reliable and decision-useful measures across schedule; cost; scope stability; quality and defect trends; risk exposure; resource capacity; delivery throughput; security and vulnerability status; release reliability; operational service performance; AI/ML performance and drift where applicable; and business outcomes and benefits.

Metrics must have defined sources, meanings and limitations. They shall not be manipulated to create an appearance of progress or compliance.

The number of tests executed, documents created or meetings held does not independently establish project quality or success.

## 15. Project Closure and Benefits Realization

Closure requires confirmation that approved deliverables have been accepted or formally dispositioned; outstanding work has an accountable owner; operational responsibilities have been transferred where applicable; records have been retained; material risks and limitations have been communicated; financial and contractual matters have been addressed where applicable; lessons learned have been captured; benefits ownership has been assigned; and the authorized closure decision has been recorded.

Benefits realization may continue after project closure. The Owner shall ensure that post-project benefits have an identified accountable business owner where relevant.

## 16. Relationship With Subordinate Standards

This Master Framework establishes common governance requirements.

The following existing documents remain authoritative for their respective disciplines:

1. Scope Management.
2. Schedule Management.
3. Cost Management.
4. Quality Management.
5. Risk Management.
6. Resource Management.

Additional standards shall extend the framework without duplicating existing detailed requirements.

Where a conflict is identified, applicable law and regulatory obligations take precedence; binding contractual obligations apply; approved enterprise governance requirements apply; this Master Framework governs common project management principles; the applicable specialist management standard governs detailed discipline requirements; and project-specific procedures apply only when consistent with the above.

Unresolved conflicts shall be escalated to the Project Owner or designated governance authority.

## 17. Framework Maintenance

Review this framework when enterprise governance requirements materially change; relevant legal or regulatory obligations change; significant lessons identify a systemic gap; new technology introduces material governance requirements; a subordinate standard creates a material conflict; or the Owner authorizes a revision.

Revisions shall be version-controlled and approved by the designated governance authority. Changes must identify their purpose, impact and affected subordinate documents.

## 18. Framework Acceptance Criteria

Framework 2.0 shall not be considered fully implemented until:

1. Enterprise governance and accountability are defined.
2. Decision authority and escalation are defined.
3. The project lifecycle and stage gates are defined.
4. The six existing management disciplines are integrated without unnecessary duplication.
5. Technical project governance is addressed.
6. Security, privacy and compliance requirements are addressed.
7. AI/ML governance is addressed where applicable.
8. Evidence and document control requirements are defined.
9. Change and exception control are defined.
10. Project closure and handover are defined.
11. Tailoring is permitted without weakening mandatory controls.
12. All subordinate documents are consistent with this framework.

## 19. Approval

**Document Owner:** ProjectManagement Framework Owner  
**Approval Authority:** Designated Project / Framework Owner  
**Document Status:** Proposed — Pending Owner Approval  
**Version:** 2.0

This document becomes the governing Master Framework only after formal approval and publication through the repository's controlled document process.

---

**End of Document**

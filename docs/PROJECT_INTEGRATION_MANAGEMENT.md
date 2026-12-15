# PROJECT INTEGRATION MANAGEMENT
## Integrated Planning, Cross-Domain Coordination and Project Control

**Framework Version:** 2.0  
**Document Type:** Enterprise Project Management Standard  
**Status:** Proposed — Pending Owner Approval  
**Parent Standard:** MASTER_PROJECT_MANAGEMENT_FRAMEWORK.md  
**Applies To:** Software, IT, AI/ML, Data and Digital Technology Projects

---

## 1. Purpose

This standard defines how a project is planned, coordinated and controlled as one integrated undertaking across its management disciplines, technical workstreams, stakeholders, suppliers and operational environment.

Integration Management ensures that individually valid plans and decisions remain collectively coherent. It identifies cross-domain impacts, resolves interfaces, maintains a consistent view of the approved project, and coordinates decisions that affect more than one discipline or delivery area.

This standard does not replace the detailed procedures in Scope, Schedule, Cost, Quality, Risk or Resource Management. Those documents remain authoritative for their respective disciplines. This standard defines how their outputs are brought together and how interactions between them are managed.

## 2. Outcomes and Governing Rules

Project Integration Management shall ensure that:

1. The project has one coherent set of approved objectives and delivery commitments.
2. Specialist plans are mutually consistent and traceable to the approved project objectives.
3. Cross-domain impacts are identified before material decisions are made.
4. Dependencies, interfaces, assumptions and constraints have accountable owners.
5. Conflicting plans, priorities or technical decisions are resolved by the appropriate authority.
6. Approved changes are reflected consistently in affected plans and records.
7. Project status represents the integrated position, not isolated workstream claims.
8. Decisions and approvals are traceable to the relevant baseline and evidence.
9. Historical records remain distinguishable from current project status.
10. Integration activities are proportionate and do not create duplicate registers or unnecessary reporting.

## 3. Scope of Integration

Integration applies across the following areas, where relevant:

- Project objectives, benefits and approved scope.
- Scope, schedule, cost, quality, risk and resource plans.
- Stakeholder, communication, issue and dependency management.
- Architecture, software delivery, data, security, privacy and AI/ML workstreams.
- Procurement, vendors, contracts and external delivery partners.
- Environments, infrastructure, deployment and operational readiness.
- Testing, acceptance, release and handover.
- Project governance, approvals, evidence and document control.

The Project Manager coordinates integration. Specialist owners remain accountable for the correctness of their domain inputs and decisions.

## 4. Roles and Responsibilities

| Role | Integration responsibility |
|---|---|
| Project Owner | Approves objectives, material trade-offs, baseline changes and decisions reserved to Owner authority |
| Sponsor | Resolves strategic conflicts and organizational constraints within delegated authority |
| Project Manager | Maintains the integrated view, coordinates interfaces, evaluates impacts, manages escalations and records decisions |
| Workstream Lead | Maintains the specialist plan, reports dependencies and impacts, and implements approved actions |
| Technical Lead / Architect | Coordinates technical interfaces, architecture dependencies and technical trade-offs |
| Security / Privacy / Compliance Reviewer | Identifies cross-workstream obligations and required specialist decisions |
| Operations Owner | Integrates operational readiness, service ownership, support and handover needs |
| Independent Checker | Independently verifies integration evidence where required |
| Delivery Team / Supplier | Provides accurate progress, constraints, dependencies and implementation evidence |

A role may be combined where proportionate, provided decision authority, competence and required independence are preserved.

## 5. Integrated Project Management Baseline

### 5.1 Baseline Components

The integrated project baseline shall reference, as applicable:

- Approved objectives and scope boundaries.
- Deliverables and acceptance criteria.
- Schedule, milestones and critical dependencies.
- Budget, cost limits and funding assumptions.
- Resource and capacity commitments.
- Quality and verification approach.
- Key risks, issues, assumptions and constraints.
- Technical architecture and delivery approach.
- Security, privacy, data and AI/ML requirements.
- Release, operational and handover requirements.
- Governance gates, approvals and decision conditions.

A single integrated plan may contain or link to specialist plans. Separate plans are acceptable where they have clear owners, versions and interfaces. Duplicate copies of the same information should be avoided.

### 5.2 Baseline Approval

The Project Manager coordinates baseline readiness and confirms that material cross-domain dependencies and assumptions have been considered.

The authorized approval authority approves the baseline in accordance with the Master Framework and the applicable Gate and Approval Policy.

A draft, forecast, working estimate or unapproved plan shall not be represented as an approved baseline.

### 5.3 Baseline Traceability

Each baseline reference should identify:

- Artifact or plan name.
- Owner.
- Version or revision.
- Approval status and approving authority.
- Effective date or decision reference.
- Related objectives, deliverables or workstreams.
- Known limitations or conditions.

When a baseline changes, the prior version and its approval history shall remain traceable.

## 6. Integrated Planning

The Project Manager shall coordinate specialist planning so that plans fit together.

Integration planning should consider:

1. **Objectives to deliverables:** Each major deliverable supports an approved objective or mandatory obligation.
2. **Deliverables to schedule:** Activities and milestones reflect dependencies, sequencing, reviews and acceptance.
3. **Schedule to resources:** Planned work is feasible against actual capacity, skills and availability.
4. **Cost to scope and schedule:** Estimates and forecasts reflect approved deliverables, timing, resource assumptions and material uncertainty.
5. **Quality to delivery:** Acceptance criteria, verification activities, rework allowance and independent review are planned.
6. **Risk to controls:** Material risks have appropriate responses, owners, dependencies and decision points.
7. **Technical to business:** Architecture, data, security, privacy and operational decisions support the intended business outcomes.
8. **Delivery to operations:** Deployment, support, monitoring, recovery and service ownership are considered before release.
9. **External interfaces:** Supplier, procurement, contractual and third-party commitments align with internal plans.
10. **Governance to evidence:** Required approvals and evidence can be produced at the relevant decision gates.

Planning depth shall be proportionate to project risk, complexity and uncertainty. Iterative and agile delivery models may use rolling-wave planning, provided approved objectives, decision authority and material commitments remain controlled.

## 7. Cross-Domain Impact Assessment

A proposed decision, event, issue or change may affect multiple project disciplines.

The Project Manager shall coordinate an impact assessment when a matter is material or has plausible cross-domain consequences.

The assessment should consider:

| Dimension | Integration question |
|---|---|
| Objectives and scope | Does it change intended outcomes, deliverables, exclusions or acceptance boundaries? |
| Schedule | Does it affect sequencing, critical path, milestones or external dates? |
| Cost | Does it change budget, forecast, contractual exposure or lifecycle cost? |
| Quality | Does it change requirements, test coverage, verification or acceptance? |
| Risk | Does it create, increase, reduce or transfer material exposure? |
| Resources | Does it affect capacity, skills, allocation or role independence? |
| Technical architecture | Does it affect interfaces, compatibility, maintainability or technical debt? |
| Security and privacy | Does it alter attack surface, access, data processing or control obligations? |
| Data and AI/ML | Does it affect data rights, provenance, model behavior, evaluation or oversight? |
| Operations | Does it affect service availability, support, monitoring, recovery or handover? |
| Stakeholders and suppliers | Does it alter commitments, dependencies, approvals or communications? |
| Compliance and contracts | Does it affect legal, regulatory, licensing or contractual obligations? |

Not every decision requires a full written assessment. The Project Manager shall record the reasoning and material findings at a level proportionate to the decision.

## 8. Interfaces and Dependencies

### 8.1 Interface Identification

Identify material interfaces between:

- Internal workstreams and delivery teams.
- Software components, APIs, platforms and infrastructure.
- Data producers, consumers and processing services.
- AI/ML models and consuming applications or users.
- Internal systems and external suppliers.
- Development, test, staging and production environments.
- Delivery teams and operational support.
- Project activities and organizational change.

Interface descriptions should identify the parties, inputs and outputs, assumptions, ownership, acceptance conditions and failure or escalation route where material.

### 8.2 Dependency Ownership

Each material dependency shall have:

- A clear description.
- A provider and receiving party, where applicable.
- An accountable owner.
- Required-by date or decision point, if relevant.
- Acceptance or completion condition.
- Status and supporting evidence.
- Impact and escalation route if unmet.

Dependencies should be maintained in the existing issue/dependency or project tracking mechanism. Do not create a duplicate register solely for this standard.

### 8.3 Dependency Failure

When a critical dependency is delayed, unavailable or invalidated, assess its effects on affected workstreams and project objectives.

The Project Manager coordinates options such as resequencing, substitution, scope adjustment, additional mitigation, escalation or suspension. Decisions beyond delegated authority require the appropriate approval.

## 9. Integrated Decision Management

Material decisions affecting multiple disciplines shall be coordinated through the authorized decision process.

A decision record should include:

- Decision identifier or reference.
- Question requiring decision.
- Context and affected deliverables or workstreams.
- Options considered.
- Cross-domain impact summary.
- Evidence, assumptions and uncertainty.
- Recommendation and rationale.
- Decision authority.
- Decision and conditions.
- Date and affected baseline/version.
- Required follow-up actions and owners.

The Project Manager facilitates decision preparation but does not assume the authority of the Owner, technical authority, security authority or other specialist decision-maker.

Where specialist authorities disagree, record the disagreement and escalate to the authority designated by the governance model. Do not resolve a specialist dispute by silently choosing the most convenient option.

## 10. Integrated Change Coordination

Changes shall follow the applicable Change and Configuration Management and Integrated Change Control requirements.

For each material change, the Project Manager coordinates:

1. Confirmation of the request and its authority.
2. Identification of affected baselines, artifacts and workstreams.
3. Cross-domain impact assessment.
4. Specialist review where required.
5. Approval or rejection by the authorized decision-maker.
6. Update of affected plans, records and configuration items after approval.
7. Communication to affected stakeholders.
8. Verification that the approved change was implemented as intended.

A change is not approved merely because work has started, a technical branch exists, a supplier has been informed or a schedule has been updated.

Emergency changes may use an authorized expedited route, with traceability and retrospective review as required by the applicable policy.

## 11. Integrated Monitoring and Reporting

The Project Manager shall maintain an integrated status view that reflects the current evidence-backed position across workstreams.

Reporting should identify:

- Overall project status and trend.
- Progress against approved objectives and deliverables.
- Milestone and dependency position.
- Budget and resource position where applicable.
- Material quality and acceptance findings.
- Significant risks, issues and blockers.
- Security, privacy, compliance or operational concerns requiring attention.
- Decisions and approvals pending.
- Approved changes since the last report.
- Forecast, assumptions and confidence limitations.
- Actions, owners and required decision dates.

A workstream marked complete does not make the overall project complete. A green status in one discipline must not conceal a material blocker in another.

Use source records and existing reporting tools where possible. Report frequency and detail shall be proportionate to project pace, risk and stakeholder needs.

## 12. Integrated Stage-Gate Coordination

Before each applicable stage gate, the Project Manager coordinates the required inputs from affected disciplines.

Gate preparation shall confirm:

- Required deliverables and evidence are identifiable.
- Specialist reviews have been completed or are explicitly outstanding.
- Cross-domain dependencies and conditions are visible.
- Material risks and exceptions are escalated.
- The correct authority is making the decision.
- The decision applies to a clearly identified version or baseline.
- Conditions have owners and completion criteria.

The Project Manager may confirm that the submission is procedurally ready for decision. This does not replace specialist approval or the formal gate decision.

A gate shall not be reported as passed until the authorized decision is recorded.

## 13. Integration of Technical Delivery

For software, IT and AI/ML projects, integration coordination shall include the following where applicable:

### 13.1 Software and Architecture

Coordinate requirements, architecture, component ownership, API and service contracts, code integration, build pipelines, environments, technical debt and version compatibility.

### 13.2 Security, Privacy and Compliance

Ensure security and privacy requirements are integrated into architecture, development, testing, release and operations. Track required reviews and unresolved findings through the appropriate specialist processes.

### 13.3 Data and AI/ML

Coordinate data availability, rights, provenance, quality, access, model dependencies, evaluation datasets, model versions, consuming systems, human oversight and monitoring obligations.

### 13.4 DevOps and Operations

Align release sequencing, environment readiness, deployment permissions, observability, incident response, backup, recovery, rollback and service ownership.

Technical integration decisions remain subject to the relevant specialist authority and technical governance standards.

## 14. Integration Risks and Conflict Resolution

Integration risks include incompatible plans, competing resource demands, inconsistent assumptions, interface failures, unowned dependencies, conflicting technical decisions, incomplete handover and inconsistent project records.

When a conflict occurs:

1. Describe the conflict and affected objectives or baselines.
2. Establish the relevant facts and evidence.
3. Identify the decision authorities and affected owners.
4. Assess material impacts and feasible options.
5. Seek resolution at the lowest authorized level.
6. Escalate unresolved or out-of-authority matters.
7. Record the decision, conditions and resulting plan changes.
8. Verify that affected parties have implemented the resolution.

Schedule pressure or convenience alone is not sufficient reason to bypass security, privacy, compliance, quality or approval controls.

## 15. Records and Evidence

Use existing project records wherever practical. Integration evidence may include:

- Approved integrated project plan or index of specialist plans.
- Baseline and version references.
- Cross-domain impact assessments.
- Interface and dependency records.
- Integrated decision records.
- Change impact and approval references.
- Stage-gate submission and decision records.
- Integrated status reports.
- Handover and operational readiness references.

Records should be concise and traceable. Do not copy complete specialist registers into an integration document when stable links or identifiers are sufficient.

## 16. Tailoring

The Project Owner may approve a proportionate integration approach based on project size, complexity, delivery method, number of workstreams, risk, supplier involvement and operational impact.

For a small project, integration may be maintained in a single concise plan and decision log. A complex program may require multiple workstream plans, formal interface ownership and regular integration reviews.

Tailoring shall not remove mandatory approvals, required specialist controls, material impact assessment, accountable ownership or evidence needed to support acceptance.

The rationale for material tailoring shall be recorded.

## 17. Integration Completion Criteria

Integration Management is effective when:

1. Project objectives and specialist plans are mutually consistent.
2. Material deliverables and dependencies have identifiable owners.
3. Cross-domain impacts are assessed before material decisions.
4. Decision authority and escalation paths are clear.
5. Approved changes are reflected in affected baselines and records.
6. Integrated status is evidence-based and does not conceal workstream blockers.
7. Stage-gate submissions include required cross-domain inputs.
8. Technical, security, data, AI/ML and operational interfaces are addressed where applicable.
9. Historical decisions and baseline versions remain traceable.
10. No unnecessary duplicate registers, reports or approval layers have been introduced.

## 18. Relationship With Other Standards

This document operates under the MASTER PROJECT MANAGEMENT FRAMEWORK and complements:

- Project Initiation Governance for intake, feasibility and initiation authorization.
- Scope Management for detailed scope definition and control.
- Schedule Management for detailed schedule planning and control.
- Cost Management for estimates, budgets and financial control.
- Quality Management for acceptance criteria, verification and non-conformance.
- Risk Management for detailed risk identification, analysis and treatment.
- Resource Management for capacity, allocation and responsibility.
- Future Stakeholder, Communication, Issue/Dependency, Change/Configuration, Technical Delivery, Security, Data, AI/ML, DevOps and Operations standards.

This document coordinates the interaction among those disciplines; it does not supersede their specialist procedures.

## 19. Document Approval

**Document Owner:** ProjectManagement Framework Owner  
**Approval Authority:** Designated Project / Framework Owner  
**Document Status:** Proposed — Pending Owner Approval  
**Version:** 2.0

This standard becomes effective only after formal approval and publication through the repository's controlled document process.

---

**End of Document**

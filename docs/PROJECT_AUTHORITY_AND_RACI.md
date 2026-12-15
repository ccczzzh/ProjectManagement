# Project Authority and RACI

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Governance standard  
**Status:** Baseline  
**Applies to:** Software, IT, AI/ML, data, and digital transformation projects

## 1. Purpose

This standard defines decision rights, accountability, delegation, and responsibility assignment across a project. It complements the Master Project Management Framework and the existing Scope, Schedule, Cost, Quality, Risk, and Resource Management standards. It establishes who may decide and who must be consulted; it does not duplicate the detailed management procedures in those standards.

The project must have one clearly identified accountable owner for each material decision and deliverable. Responsibility may be shared; accountability must not be ambiguous.

## 2. Operating principles

1. **Single-point accountability:** Each decision, approval, baseline, and acceptance has one named accountable authority.
2. **Authority follows mandate:** A role may decide only within its approved remit, delegated limits, and applicable law or policy.
3. **Separation of duties:** Where risk or materiality warrants it, the person producing work must not be its sole independent checker or approver.
4. **Proportionate independence:** Independent checking is risk-based; low-risk routine work need not acquire unnecessary approval layers.
5. **Evidence-based decisions:** Material decisions record the decision, authority, rationale, date, conditions, and supporting evidence.
6. **No transfer of accountability by automation:** AI agents, scripts, and tools may assist but do not assume human or organisational accountability.
7. **Escalate exceptions, not routine work:** Decisions within delegated tolerances remain with the delegated role.

## 3. Core roles and authority

### 3.1 Project Owner

The Project Owner is the single accountable business authority for the project outcome.

- Owns the business need, intended outcomes, and continued justification.
- Appoints or confirms the Sponsor and Project Manager and ensures appropriate decision authorities are named.
- Approves the project mandate and material changes to objectives, scope, outcomes, or risk exposure, subject to enterprise authority.
- Resolves escalated business-priority and ownership conflicts.
- Accepts residual business risk only where authorised and never overrides mandatory legal, security, privacy, safety, or regulatory controls.
- Confirms final business acceptance or names an authorised acceptor.

### 3.2 Sponsor

The Sponsor champions the project and provides executive direction within the authority delegated by the Project Owner or governance body.

- Secures organisational support and resolves cross-functional barriers.
- Chairs or convenes governance decisions where assigned.
- Recommends or approves funding and material changes only within documented financial and organisational limits.
- Monitors strategic alignment, benefits, and continued viability.
- Escalates decisions beyond delegated authority.

A Sponsor is not automatically the Project Owner and may not approve matters reserved to the Owner or enterprise governance.

### 3.3 Project Manager (PM)

The PM is accountable for integrated day-to-day management and coordination, within the approved mandate and tolerances.

- Maintains the integrated plan, delivery coordination, status, dependencies, and decision/action records.
- Coordinates scope, schedule, cost, quality, risk, resource, stakeholder, and technical management.
- Makes routine delivery decisions within approved baselines and delegated tolerances.
- Initiates impact assessment and change control; does not self-authorise changes outside delegated limits.
- Ensures gate evidence is assembled and decisions are requested from the correct authority.
- Escalates forecast breaches, unresolved conflicts, material risks, and control exceptions promptly.

The PM does not replace technical, security, privacy, legal, financial, or business acceptance authorities.

### 3.4 Technical Lead / Solution Architect

- Owns technical design coordination and technical integrity within approved architecture and standards.
- Recommends architecture, technology, integration, and engineering decisions.
- Ensures technical assumptions, interfaces, constraints, and non-functional requirements are visible.
- Approves technical decisions only where explicitly delegated.
- Escalates material architecture deviations, unresolved technical risk, and operational readiness concerns.

### 3.5 Delivery Lead / Workstream Lead

- Plans and coordinates assigned work packages and delivery teams.
- Assigns work within approved capacity and role authority.
- Reports progress, forecasts, dependencies, and issues accurately.
- Verifies completion of assigned work before submission for acceptance.
- Cannot change project baselines or accept project-level risk unless specifically delegated.

### 3.6 Designer / Producer

The Designer or Producer creates the deliverable, design, code, analysis, or evidence and is responsible for its correctness and traceability. The producer must disclose assumptions, limitations, known defects, and use of AI-generated or third-party material where relevant.

### 3.7 Independent Checker / Quality Reviewer

- Checks work against defined acceptance criteria and evidence requirements.
- Records findings objectively and distinguishes verified facts from assumptions.
- Must have sufficient competence and practical independence for the risk level.
- Does not silently modify the producer's work or accept unresolved material findings.
- A checker is not automatically the business acceptor or risk owner.

For high-impact, safety-critical, security-sensitive, privacy-sensitive, or regulated work, independence and competence requirements must be explicitly defined before execution.

### 3.8 Control specialists

Security, privacy, data protection, legal, compliance, safety, finance, procurement, and operational specialists provide advice, assurance, or formal approval within their professional remit. Their mandatory approval cannot be replaced by PM or Sponsor approval.

### 3.9 Governance body / Steering Committee

A governance body makes decisions reserved to it by the project mandate or enterprise policy, such as strategic direction, funding beyond delegated limits, major scope or tolerance changes, and continuation or termination. Its membership, quorum, decision rules, and delegated limits must be documented.

### 3.10 AI agents and automated systems

AI agents and automation may draft, analyse, classify, test, monitor, or execute specifically authorised bounded tasks. They:
- have no inherent approval, risk-acceptance, budget, employment, or statutory authority;
- must operate within defined access, data, and action permissions;
- must preserve reviewable outputs and relevant provenance where material;
- require an identified human owner for consequential decisions and actions.

## 4. Decision-rights model

| Decision | Default accountable authority | Required input / control |
|---|---|---|
| Project mandate and business outcome | Project Owner or delegated enterprise authority | Sponsor, PM, affected business owners |
| Project initiation / funding | Authority defined by investment and financial policy | Business case, Finance, Sponsor |
| Integrated delivery plan | PM | Workstream leads and relevant specialists |
| Routine work sequencing within baseline | PM / delegated Workstream Lead | Affected delivery teams |
| Technical design within approved architecture | Technical Lead | Architecture and engineering specialists |
| Material architecture exception | Designated Architecture Authority | Security, operations, data, affected owners |
| Baseline or material scope change | Authority that owns the affected baseline / governance body | PM impact assessment; affected control owners |
| Security control acceptance | Designated Security Risk Owner | Security specialist; evidence |
| Privacy impact / lawful processing decision | Designated Privacy or Data Controller authority | Privacy specialist and legal advice as required |
| Residual business risk | Named risk owner with sufficient delegated authority | PM and relevant control specialists |
| Quality verification | Competent checker / assurance role | Acceptance criteria and evidence |
| Business deliverable acceptance | Named business acceptor / Project Owner delegate | Checker findings and operational input |
| Production release | Release authority defined by operational policy | Engineering, security, service owner, change controls |
| Project closure | Project Owner or delegated governance authority | PM closure evidence and receiving owner |

This table is a default allocation. The project mandate, enterprise policies, statutory obligations, and explicit delegation take precedence where they impose stricter or more specific authority.

## 5. RACI model

**R** = Responsible for performing the work. **A** = Accountable for the outcome or decision (one A per activity). **C** = Consulted before the decision or work. **I** = Informed.

| Activity | Owner | Sponsor | PM | Tech Lead | Workstream Lead / Producer | Checker | Control Specialist |
|---|---:|---:|---:|---:|---:|---:|---:|
| Define business outcomes | A | R | C | C | I | I | C |
| Approve project mandate | A | R | C | C | I | I | C |
| Maintain integrated plan | I | C | A/R | C | R | I | C |
| Manage delivery work packages | I | I | A | C | R | I | C |
| Develop technical solution | I | I | C | A | R | C | C |
| Conduct independent verification | I | I | C | C | C | A/R | C |
| Assess integrated change impact | C | C | A/R | R | R | C | C |
| Approve material business change | A | R* | C | C | I | I | C |
| Accept security/privacy control risk | I | I | C | C | R* | C | A/R* |
| Accept business deliverable | A/R* | C | C | C | R | C | C |
| Prepare gate recommendation | I | C | A/R | R | R | C | C |
| Make reserved gate decision | A* | R* | C | C | I | C | C |
| Approve project closure | A | C | R | C | I | C | C |

* Only where the role is formally delegated or designated. For security/privacy risk acceptance, the A must be the authorised risk owner or accountable controller, not merely the specialist providing advice. Each project must tailor this matrix to named people and remove any ambiguity before the relevant work begins.

## 6. Delegation and limits

A delegation record must specify:
- delegator and delegate;
- decision or activity being delegated;
- financial, schedule, scope, risk, technical, and duration limits as applicable;
- effective date and expiry or revocation conditions;
- decisions explicitly excluded from delegation;
- required consultation, evidence, and reporting.

Delegation transfers decision authority only to the stated extent; it does not remove the delegator's oversight obligations or transfer statutory accountability where law prevents it. Silence is not approval. Authority must not be inferred from seniority, job title, tool access, or past practice.

## 7. Escalation and conflict resolution

Escalate when a decision:
- exceeds a delegated tolerance or approved baseline;
- creates material cross-project, customer, operational, security, privacy, legal, safety, or regulatory impact;
- has no clearly authorised decision owner;
- is blocked by unresolved disagreement or conflicting obligations;
- requires risk acceptance beyond the current risk owner's authority.

The PM records the issue, decision required, options, impacts, recommendation, deadline, and consequences of delay, then routes it to the correct authority. Immediate threats to people, data, services, or legal compliance follow applicable incident and emergency procedures without waiting for routine governance.

Where Producer and Checker disagree, preserve both positions and the evidence, seek a competent independent adjudicator proportionate to the issue, and keep material findings open until resolved or formally dispositioned by an authorised authority. A business authority may accept business trade-offs but cannot waive mandatory controls outside its remit.

## 8. Conflicts of interest and independence

Individuals must disclose actual, potential, or perceived conflicts that could impair objective judgement. The governance authority determines mitigation, which may include recusal, reassignment, independent review, or additional evidence. The person whose work is being checked must not be the sole checker for material or high-risk deliverables.

## 9. Project-specific authority schedule

At initiation, record at minimum:

| Authority / role | Named person or role | Delegated scope / limit | Alternate | Evidence location |
|---|---|---|---|---|
| Project Owner | To be assigned | Business outcomes and reserved decisions | To be assigned | Project record |
| Sponsor | To be assigned | As delegated | To be assigned | Project record |
| PM | To be assigned | Day-to-day management tolerances | To be assigned | Project record |
| Technical Lead | To be assigned | Technical remit | To be assigned | Project record |
| Security risk owner | To be assigned where applicable | Security risk acceptance | To be assigned | Risk register |
| Privacy / data authority | To be assigned where applicable | Privacy and data decisions | To be assigned | Project record |
| Business acceptor | To be assigned | Defined deliverables | To be assigned | Acceptance record |
| Independent checker | To be assigned by deliverable | Verification scope | To be assigned | Quality record |
| Release authority | To be assigned where applicable | Release decision | To be assigned | Release record |

Unassigned roles must be explicitly marked not applicable with rationale; they must not be silently assumed.

## 10. Records and review

Maintain the approved authority schedule, RACI, delegation records, material decisions, conflict disclosures and resolutions, and acceptance records under the Project Document Control standard. Review them at initiation, material organisational or scope change, relevant stage gates, and when a role changes.

## 11. Tailoring

Tailor role names and the RACI to project size and risk. A small project may combine roles where no conflict of interest or mandatory separation is created. High-risk work requires stronger separation, documented competence, and explicit control-owner approval. Tailoring must preserve one accountable decision owner and all mandatory control obligations.

## 12. Related standards

- Master Project Management Framework
- Project Initiation Governance
- Project Integration Management
- Project Gate and Approval Policy
- Project Document Control
- Scope, Schedule, Cost, Quality, Risk, and Resource Management standards

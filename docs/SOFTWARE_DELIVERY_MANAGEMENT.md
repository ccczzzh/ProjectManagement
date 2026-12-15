# Software Delivery Management

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Technical project management standard  
**Status:** Baseline  
**Applies to:** Software products, applications, platforms, integrations, automation, and software-enabled change

## 1. Purpose and boundaries

This standard establishes proportionate governance for planning, building, verifying, accepting, and releasing software outcomes. It connects business intent and approved requirements to engineering delivery and operational ownership.

It governs delivery assurance and lifecycle coordination, not a mandatory methodology, toolchain, branching model, coding style, or detailed test procedure. Teams may use iterative, incremental, agile, hybrid, or plan-driven methods. The six core management standards remain authoritative for scope, schedule, cost, quality, risk, and resources. This standard does not duplicate them.

## 2. Principles

- Deliver usable, valuable increments with clear acceptance boundaries.
- Maintain traceability from approved outcomes and requirements to design, implementation, verification, release, and operation.
- Make quality, security, privacy, accessibility, resilience, and operability part of delivery, not late-stage additions.
- Use automated checks where reliable and proportionate; automation does not replace accountable review.
- Keep work in progress and batch size appropriate to capacity and risk.
- Separate delivery completion, acceptance, release authorisation, and production deployment.
- Preserve reproducible evidence for material claims and exact delivered versions.
- Reuse established engineering standards and pipelines; avoid duplicate governance registers.

## 3. Delivery approach and lifecycle

At initiation or planning, the PM and delivery lead record the chosen lifecycle and why it fits uncertainty, criticality, dependencies, regulation, and release constraints. The approach may combine discovery, iterative development, integration, verification, deployment, and transition.

A typical delivery lifecycle is:

1. **Discover and frame:** clarify user/business problem, outcomes, constraints, feasibility, stakeholders, and delivery options.
2. **Shape and plan:** establish product ownership, requirements/backlog, architecture constraints, acceptance approach, dependencies, estimates, release strategy, and delivery capacity.
3. **Build and integrate:** implement prioritised work using controlled source, dependencies, environments, and review practices.
4. **Verify:** evaluate functional and non-functional requirements, security/privacy controls, integration, accessibility, resilience, and operational readiness as applicable.
5. **Accept and release:** obtain authorised acceptance and separate release/deployment approvals required by policy.
6. **Operate and learn:** monitor outcomes, incidents, defects, user feedback, and benefits; feed evidence into prioritisation and improvement.

Tailor or combine stages where the decision intent and required controls remain clear.

## 4. Requirements and backlog traceability

The accountable business/product owner approves intended outcomes and material priorities. Requirements may be expressed as specifications, user stories, use cases, service objectives, interface contracts, or other fit-for-purpose forms.

For material requirements, retain:
- unique identifier or stable reference, source, rationale, owner, priority, and status;
- measurable acceptance criteria and relevant non-functional constraints;
- dependencies, assumptions, data/security/privacy implications, and affected users;
- links to design/architecture decisions, implementation changes, verification evidence, release, and acceptance.

A backlog is a prioritisation and work-management mechanism, not by itself an approved scope baseline or authority to expand commitments. Changes to approved outcomes or tolerances follow Change and Configuration Management. Record deferred, rejected, split, or superseded requirements without silently losing their history.

## 5. Planning and delivery control

The delivery plan or equivalent records:
- product/delivery owner, technical lead, contributors, and decision authorities;
- delivery increments, milestones, release objectives, and acceptance points;
- estimates, capacity assumptions, critical dependencies, and external interfaces;
- environments, tooling, suppliers, build and deployment constraints;
- verification strategy, test environments/data, security/privacy assurance, and evidence needs;
- operational support, monitoring, migration, rollback, and handover expectations.

Use the existing Schedule, Cost, Resource, Risk, and Integration standards for their respective controls. Track delivery flow and forecast using measures suited to the method; do not equate activity, story points, commits, or code volume with business value or completion.

## 6. Engineering controls

Projects shall identify and apply relevant organisational engineering standards. Depending on materiality, controls may include:
- peer review and appropriate separation between author and reviewer;
- controlled source repositories, branch protections, access permissions, and attributable changes;
- dependency inventory, approved package sources, licence review, and vulnerability handling;
- reproducible or traceable builds, artifact integrity, and provenance;
- secrets management and secure configuration outside source code;
- code analysis, test automation, infrastructure validation, and policy checks;
- controlled development, test, staging, and production environments;
- accessibility, usability, performance, reliability, maintainability, and compatibility practices.

Exceptions require a documented rationale, scope, owner, expiry or review date, compensating controls, and approval from the authority responsible for the affected requirement. Mandatory legal, security, privacy, safety, and contractual obligations cannot be waived by a project convenience decision.

## 7. Verification, defects, and acceptance

Define verification methods against approved acceptance criteria and material risks. Reuse valid evidence where the exact version, environment, configuration, and conditions remain applicable. Repeat checks only where a change, failure, expiry, evidence gap, or policy requires it.

Verification may include unit, component, integration, system, regression, performance, accessibility, security, privacy, resilience, recovery, and user acceptance activities. Select tests according to product risk and intended use.

Record material defects with affected version, impact, severity/priority, owner, disposition, workaround or restriction, target resolution, and retest evidence. Distinguish accepted limitations from unresolved defects. A defect closure claim requires evidence appropriate to the fix.

Acceptance records the authorised acceptor, exact deliverable/version, criteria, evidence, known limitations, conditions, and decision. Technical verification, business acceptance, and operational readiness are distinct decisions; one does not automatically imply the others.

## 8. Release and deployment readiness

Before a release or deployment, confirm as applicable:
- release scope and exact artifact/configuration identifiers;
- approved change and release authority, including service-owner approval for live environments;
- required verification and unresolved defect disposition;
- security, privacy, data, architecture, supplier, and compliance conditions;
- migration, backup, rollback, recovery, and communication plans;
- monitoring, alerting, support ownership, runbooks, capacity, and incident response;
- user/customer impact, accessibility, training, and support arrangements;
- release notes, known issues, and traceability to acceptance.

A project gate or business acceptance does not grant production access or replace operational change authorisation. Record deployment outcome and reconcile what was actually released against the approved configuration. Failed or partial deployment is reported accurately and managed through incident/change procedures.

## 9. Metrics and improvement

Use a small set of decision-useful measures, such as delivery predictability, lead/cycle time, deployment frequency where relevant, change failure/recovery, escaped defects, service reliability, user outcomes, and accessibility or security remediation. Define calculation, source, owner, time window, and limitations. Avoid targets that encourage unsafe releases, inflated estimates, suppressed defects, or vanity metrics.

Review lessons at meaningful intervals and translate material findings into owned improvements. Do not create a separate improvement process where an existing issue, risk, quality, or retrospective mechanism is sufficient.

## 10. Records and tailoring

Use Project Document Control and Change and Configuration Management for authoritative records, versions, approvals, and configuration integrity. Retain only evidence needed for decisions, obligations, acceptance, operation, and audit.

A low-risk internal script may need concise requirements, review, verification, and owner acceptance. A customer-facing, safety-relevant, regulated, sensitive-data, high-availability, or AI-integrated product requires stronger traceability, independent assurance, security/privacy review, release controls, and operational evidence.

## 11. Related standards

- Master Project Management Framework
- Project Integration Management
- Project Authority and RACI; Project Gate and Approval Policy
- Project Document Control; Change and Configuration Management
- Scope, Schedule, Cost, Quality, Risk, and Resource Management standards
- Issue and Dependency Management; Project Closure and Handover Management
- Architecture and Technical Decision Management
- Security, Privacy and Compliance Management
- Data Governance Management
- Applicable organisational SDLC, engineering, testing, release, service, and accessibility policies

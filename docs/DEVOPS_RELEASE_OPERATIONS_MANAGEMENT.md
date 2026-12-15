# DevOps, Release and Operations Management

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Technical delivery and operational governance standard  
**Status:** Baseline  
**Applies to:** Software products, platforms, cloud/infrastructure services, data platforms, AI/ML services, integrations, and technology-enabled operations

## 1. Purpose and boundaries

This standard governs the project-to-service interface across build, integration, release, deployment, service transition, and early-life operation. It establishes accountability for delivery pipelines, release integrity, operational readiness, service acceptance, and controlled transition.

It complements Software Delivery Management and Project Closure and Handover Management. It does not replace detailed engineering runbooks, IT service management processes, incident response, change enablement, infrastructure standards, or service-owner authority. A project approval does not itself authorise production access or a live change.

## 2. Principles

- Design for operability, supportability, resilience, security, and recoverability from the outset.
- Automate repeatable delivery controls where reliable, observable, and proportionate.
- Preserve traceability from source and configuration to build artifact, test evidence, release, and deployed version.
- Separate development, verification, release approval, and production operation according to risk and policy.
- Use least privilege and controlled promotion between environments.
- Make deployment, rollback, recovery, and failure handling explicit.
- Assign a receiving service owner before production transition.
- Measure service outcomes and delivery performance without encouraging unsafe change.
- Reuse existing organisational platforms and processes rather than creating parallel operations governance.

## 3. DevOps operating model and responsibilities

At planning, identify product/service owner, delivery lead, platform/DevOps owner, service owner, security owner, data/model owners where relevant, support teams, and release authority. Clarify who builds, approves, deploys, monitors, responds, and accepts operational risk.

Cross-functional teams may share responsibilities, but production authority, privileged access, incident command, and risk acceptance must remain attributable. Where separation of duties is required, the same individual must not perform incompatible approval and execution roles.

Define service boundaries, support model, service hours, criticality, service-level objectives, recovery objectives, escalation, supplier dependencies, and operational budget assumptions. Use the existing Resource, Risk, Cost, and Integration standards for related management.

## 4. Environments and delivery pipelines

Identify development, test, staging, and production environments as applicable, including ownership, data classification, access, network boundaries, configuration, and permitted activities.

Pipeline governance may include:
- controlled source and pipeline definitions with attributable changes;
- managed runners/agents, identities, secrets, certificates, and signing keys;
- dependency pinning or controlled resolution, provenance, licence and vulnerability checks;
- reproducible or traceable builds and artifact integrity verification;
- automated tests, policy checks, code analysis, and deployment validation;
- approval gates and controlled promotion of the same verified artifact;
- restricted production credentials and auditable deployment actions;
- logs, retention, failure handling, and protection against pipeline tampering.

Do not store credentials in source code or logs. Do not assume a green pipeline proves business acceptance, production safety, or compliance. Exceptions require scope, rationale, compensating controls, authority, and review/expiry.

## 5. Configuration and release identification

Each release identifies the exact version or digest of deployable artifacts, source revision, configuration, infrastructure definitions, dependencies, data/model versions where applicable, and relevant environment. Record release notes, included changes, known defects, compatibility constraints, approvals, and evidence links.

Configuration changes follow Change and Configuration Management. Environment-specific configuration and secrets are managed through approved secure mechanisms. Production configuration drift is monitored and reconciled through authorised processes. Preserve the ability to identify what is running and reconstruct the relevant release state.

## 6. Release planning and readiness

A release plan states purpose, scope, target environment, deployment window or constraints, owner, dependencies, customer/user impact, communications, and success criteria.

Before release, confirm as applicable:
- approved scope, change records, and release authority;
- exact artifacts and configuration identifiers, provenance, and integrity;
- required tests, security/privacy checks, performance and resilience evidence;
- unresolved defects, exceptions, and residual risks with authorised disposition;
- capacity, compatibility, migration, backup, rollback, and recovery arrangements;
- monitoring, alerts, dashboards, runbooks, support rota, and incident escalation;
- supplier readiness, external dependencies, and service communications;
- training, accessibility, user support, and receiving-owner acceptance.

Readiness evidence must apply to the actual release candidate and target environment. A test result for another version or environment is not silently transferable.

## 7. Deployment and rollback

Deployment must use the approved procedure, authorised identity, and defined target. Record start/end outcome, deployed version, operator or automation identity, approvals, deviations, verification, and any partial failure.

The deployment plan defines health checks, validation, stop conditions, rollback or forward-fix criteria, data/schema compatibility, and decision authority. Rollback may not be safe for irreversible data changes; such cases require a tested recovery or compensating approach. If deployment fails, stop further promotion, protect users/data, invoke incident or change procedures as appropriate, and report the actual state. Never describe a partial or failed deployment as successful.

## 8. Service readiness and operational acceptance

The receiving service owner confirms readiness for the service's intended support model. Evidence may include:
- service description, ownership, dependencies, architecture and configuration records;
- service-level objectives, capacity, availability, resilience, and recovery arrangements;
- monitoring, alerting, logs, dashboards, runbooks, and knowledge articles;
- incident, problem, vulnerability, change, backup, and disaster recovery procedures;
- support skills, access, on-call/escalation, supplier contacts, and service hours;
- security/privacy controls, data handling, retention, and audit obligations;
- known errors, technical debt, residual risks, and remediation commitments;
- user communications, training, accessibility, and support arrangements.

Operational acceptance is explicit and may be conditional. Conditions require owners, due dates, restrictions, and escalation. Project closure and business acceptance remain separate decisions.

## 9. Service monitoring and improvement

Define service indicators based on user and business outcomes, such as availability, latency, error rate, throughput, saturation, recovery, data freshness, model/service quality, and support demand. Establish service-level objectives or thresholds where justified, with data sources, measurement windows, ownership, and response actions.

Monitor deployment health, change failure, recovery time, incidents, vulnerabilities, capacity, cost, and user impact. Use alert thresholds that are actionable and have a response owner. Review trends and recurring incidents through existing problem, risk, quality, and improvement mechanisms; avoid duplicating registers.

## 10. Incident, problem, and continuity interfaces

Operational incidents are handled under the organisation's incident command and communications procedures. The project team supports investigation and remediation but does not supersede the designated incident lead. Preserve relevant evidence and protect sensitive operational details.

For critical services, establish continuity, backup, restoration, disaster recovery, and resilience tests proportionate to impact. Define recovery time and recovery point objectives where applicable and obtain service-owner approval. Record test scope, conditions, outcomes, limitations, and corrective actions.

## 11. Handover, early-life support, and exit

Plan transition with the receiving owner from project initiation. Define early-life support/stabilisation period, entry/exit criteria, defect triage, escalation, knowledge transfer, and responsibility boundaries. Transfer service assets, access ownership, supplier contacts, operational records, data/model stewardship, known limitations, and open actions through Project Closure and Handover Management.

At exit or decommissioning, revoke access, retire infrastructure and credentials, preserve required records, migrate or dispose of data appropriately, terminate supplier dependencies, and verify that residual services and integrations are safely removed.

## 12. Evidence and tailoring

Maintain pipeline controls, artifact identities, release decisions, deployment records, readiness evidence, operational acceptance, monitoring definitions, incidents references, recovery tests, and handover records under Project Document Control.

A low-risk internal tool may use a simple controlled release and named owner. A customer-facing, critical, regulated, high-availability, sensitive-data, or AI-enabled service requires stronger segregation, evidence, monitoring, recovery, independent review, and formal operational acceptance.

Related standards: Master Project Management Framework; Project Integration Management; Software Delivery Management; Architecture and Technical Decision Management; Security, Privacy and Compliance Management; Data Governance Management; Change and Configuration Management; Project Gate and Approval Policy; Project Closure and Handover Management; Project Risk and Resource Management.

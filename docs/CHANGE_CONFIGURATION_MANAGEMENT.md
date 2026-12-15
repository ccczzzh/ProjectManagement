# Change and Configuration Management

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Enterprise management standard  
**Status:** Baseline  
**Applies to:** Software, IT, AI/ML, data, and digital transformation projects

## 1. Purpose and boundaries
Establishes integrated control over changes to approved project baselines and identification/control of configuration items needed to deliver, verify, release, and operate outcomes.

**Change management** governs whether a proposed change is justified, assessed, authorised, implemented, and verified. **Configuration management** identifies what items/versions exist, their relationships, and how integrity/status are maintained. This is distinct from organisational change (people/adoption), IT service change enablement, and detailed source-control/build/deployment procedures; link those processes where applicable.

## 2. Principles
- No material baseline change without impact assessment and approval by the authority owning the affected baseline.
- Preserve approved baselines and history of proposed, approved, rejected, and implemented changes.
- Apply controls proportionate to impact, risk, reversibility, and urgency.
- Identify critical deliverables and evidence by controlled configuration/version.
- Maintain traceability from requirements and decisions through design, build, test, release, and operation.
- Separate request, assessment, approval, implementation, and verification where materiality warrants.
- Emergency change is exceptional, bounded, documented, and retrospectively reviewed.
- Reuse existing authorised change processes and registers.

## 3. Definitions
- **Baseline:** approved reference for scope, schedule, cost, quality, architecture, or another controlled dimension.
- **Change request (CR):** proposal to modify an approved baseline, requirement, deliverable, design, configuration, or committed outcome.
- **Configuration item (CI):** item requiring identification/control for delivery, verification, release, or operation.
- **Configuration baseline:** approved set of identified configuration items and versions.
- **Deviation/waiver:** authorised bounded departure from a requirement/standard where legally and policy permissible.
- **Emergency change:** time-critical change needed to address urgent threat, incident, or material service impact.

## 4. Identification and classification
Changes may arise from business priorities, requirements, discovery, design, defects, risks, security findings, supplier updates, legislation, data changes, user feedback, incidents, or operational constraints.

Classify as editorial/admin correction with no material effect; routine change within delegated tolerance; material baseline change; technical/configuration change; security/privacy/data/AI/compliance change; release/operational change under service policy; or emergency change. Identify affected baseline/CI. Implementing already-approved scope is not automatically a baseline change but remains subject to engineering/configuration controls.

## 5. Change request
A material request records:
- identifier, requester, date, reason, current/proposed state;
- business value, obligation, defect, risk, or incident driving it;
- affected scope, requirements, deliverables, baselines, CIs, and versions;
- impact on schedule, cost, resources, quality, benefits, users, operations, suppliers;
- architecture, interfaces, data, model, security, privacy, legal, and compliance impacts;
- alternatives including no change; implementation, test, migration, rollback, verification;
- risks, assumptions, dependencies, residual exposure, recommendation, authority, deadline.

Low-impact routine changes may use a lighter record if affected item, authority, and traceability remain clear.

## 6. Integrated impact assessment
The PM coordinates assessment of scope/acceptance criteria; critical path/milestones; cost/funding/capacity/contracts; quality/reliability/performance/accessibility/maintainability; architecture/technical debt/interfaces/reversibility; data lineage/quality/retention/residency and model behaviour; security threats/access/secrets/vulnerabilities and privacy; legal/regulatory/safety/contractual duties; operations/support/service levels/resilience/monitoring/recovery; stakeholder/training/adoption/benefits; and evidence/test coverage/previous approvals potentially invalidated.

Identify assumptions and uncertainty. Insufficient evidence requires deferral, bounded discovery, or explicit acceptance by an authorised risk owner.

## 7. Authority and outcomes
Project Authority and RACI defines decision rights. Outcomes:
| Outcome | Meaning |
|---|---|
| APPROVED | Authorised within stated scope, limits, and effective version |
| APPROVED_WITH_CONDITIONS | Authorised subject to explicit conditions/restrictions |
| DEFERRED / HOLD | More evidence, consultation, funding, or authority required |
| REJECTED | Not authorised |
| WITHDRAWN | Request withdrawn by requester/authority |
| CANCELLED | Approved change will not be implemented; impacts recorded |

Record authority, date, affected baseline/configuration, conditions, and implementation limits. PM approval is limited to explicit delegated tolerances. No project authority may waive law, contractual duties, or non-delegable security, privacy, safety, or regulatory obligations.

## 8. Implementation and verification
After approval: update affected plan/baseline/requirements/design/configuration; communicate changed commitments; plan resources, dependencies, tests, migration and rollback; implement the authorised version/environment; verify against acceptance/control criteria; update traceability, release, operational, and evidence records; close only after verification or authorised cancellation. Approval is not proof of implementation. Failed verification requires recording and assessment for rollback, containment, or further change.

## 9. Configuration identification and control
Identify CIs proportionate to criticality, including requirements/specifications; architecture/interface contracts; source code, libraries, dependencies, build scripts/artifacts; infrastructure-as-code and environment configuration; databases, schemas, pipelines, datasets and transformations; AI/ML models, weights, controlled prompts/templates, evaluation sets and serving configuration; test cases/data references/results; deployment packages, manifests, runbooks and operational configuration; supplier deliverables and third-party components.

For each controlled CI record identifier, owner, immutable version/reference, status, location, relationships, and approval/change history. Define formal configuration baselines and timing.

Maintain integrity using suitable access control, version control, protected branches, immutable storage, checksums/signatures, build provenance, release manifests, and controlled environment promotion. Status records must show current approved version, change history/authority, traceability to requirements/tests/releases/services, downstream impacts, and whether deployed items match approved configuration. Reconcile critical items at gates, releases, and handovers.

## 10. Emergency change
Use an expedited path only where delay creates material threat or impact. Define urgency; obtain designated approval where practicable; limit scope/access/duration/environment; record implementation and rollback; verify service/security/data integrity; complete prompt retrospective review; record residual risks and corrective actions. If prior approval is impossible, applicable incident/emergency policy governs immediate action and subsequent review. Emergency is not a routine shortcut.

## 11. Organisational and service interfaces
For changes to people, processes, roles, policies, or customer behaviour, coordinate impact assessment, readiness, communications, training, adoption support, and benefits. For live services/production, follow service owner change enablement and release policy; project approval does not replace operational authorisation.

## 12. Records, reporting, and tailoring
Maintain or link change requests/decisions, approved baselines and CI register, implementation/verification evidence, emergency reviews, exceptions/waivers, configuration audit findings, and links to risks/issues/dependencies/releases/communications. Use authoritative tools and Project Document Control. Report material pending decisions, ageing requests, unapproved changes, failures, and configuration discrepancies.

Tailor depth to impact, reversibility, deployment exposure, and regulation. Documentation corrections may use a light path; production, sensitive-data, AI/ML, safety-critical, high-availability, and regulated changes require stronger evidence, separation of duties, and specialist approval. Preserve traceability, authority, mandatory controls, and identification of what was approved/delivered.

## 13. Related standards
- Master Project Management Framework
- Project Integration Management
- Project Authority and RACI
- Project Gate and Approval Policy
- Project Document Control
- Issue and Dependency Management
- Project Manager Risk Management
- Scope, Schedule, Cost, Quality, and Resource Management standards
- Applicable software delivery, architecture, security, privacy, data, AI, DevOps, and service change policies

# Project Document Control

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Governance standard  
**Status:** Baseline  
**Applies to:** Software, IT, AI/ML, data, and digital transformation projects

## 1. Purpose

This standard establishes minimum controls for project documents, records, evidence, versions, approvals, and retention. It provides a reliable source of truth without requiring unnecessary paperwork. It complements the Master Project Management Framework and the existing management standards; it does not prescribe a particular vendor tool or duplicate technical configuration-management procedures.

## 2. Principles

1. **One authoritative location:** Each controlled artefact has a declared authoritative repository or system of record.
2. **Traceability:** Material decisions, approvals, changes, acceptance, and evidence link to the relevant project, deliverable, baseline, and version.
3. **Right-sized control:** Apply stronger access, review, integrity, and retention controls to higher-risk or regulated records.
4. **Version clarity:** Users can distinguish draft, under review, approved, superseded, and archived material.
5. **Preserve history:** Do not silently overwrite or delete approved records, audit evidence, or decision history.
6. **Data minimisation:** Store only information needed for the project and its obligations; avoid unnecessary sensitive or personal data.
7. **Findability and usability:** Records must be retrievable by authorised people for delivery, operations, assurance, audit, and handover.

## 3. Scope and record categories

Controlled project information includes, where applicable:

- mandate, business case, objectives, scope, assumptions, constraints, and acceptance criteria;
- integrated plans, estimates, schedules, budgets, resource plans, and baselines;
- requirements, designs, architecture decisions, technical specifications, and interface agreements;
- risk, issue, dependency, change, decision, action, and assumption registers;
- quality plans, test plans, test results, reviews, defects, non-conformances, and acceptance records;
- security, privacy, legal, compliance, safety, data, AI/model, and supplier assurance records;
- gate submissions, approvals, delegated authority, exceptions, and risk acceptances;
- release, deployment, operational readiness, handover, service, and closure records;
- status reports, stakeholder communications, lessons learned, and benefits measures.

Routine working notes need not be formally controlled unless they support a material decision, obligation, acceptance, or evidence claim.

## 4. Repository and ownership

At initiation, the PM must identify:
- the authoritative project workspace and its owner;
- approved systems for source code, issues, requirements, test results, financial records, and operational configuration where separate systems are used;
- access groups and approval to grant or revoke access;
- naming, metadata, versioning, backup, retention, and export arrangements;
- record owners and custodians for key artefact classes;
- the location of the project index or document register.

A project may use multiple systems of record. The project index must identify which system is authoritative for each record type and provide stable references or links. Copies are convenience views, not competing sources of truth.

## 5. Minimum metadata

Controlled artefacts should carry metadata appropriate to their type:

| Metadata | Requirement |
|---|---|
| Project identifier | Required |
| Title / artefact type | Required |
| Owner / accountable role | Required |
| Author or producing team | Required where applicable |
| Status | Required |
| Version or immutable identifier | Required for controlled baselines and evidence |
| Created / updated date | Required where supported |
| Approval authority and date | Required for approved artefacts |
| Related baseline, deliverable, gate, or change | Required where relevant |
| Classification / sensitivity | Required where information handling needs it |
| Retention / disposal category | Required where organisational policy defines one |

Avoid duplicating metadata that the authoritative platform reliably maintains.

## 6. Status and version control

Use consistent lifecycle states:

- **DRAFT:** work in progress; not approved for reliance as a baseline.
- **IN_REVIEW:** submitted for review; approval not yet granted.
- **APPROVED / BASELINED:** authorised for the stated purpose and scope.
- **APPROVED_WITH_CONDITIONS:** approved only within recorded restrictions and conditions.
- **SUPERSEDED:** replaced by a later approved version; retained where required for traceability.
- **WITHDRAWN:** formally withdrawn from use, with reason and authority recorded.
- **ARCHIVED:** retained for reference or obligations; not current for execution.

Version identifiers must be unambiguous. Use repository-native immutable commit IDs, release IDs, document versions, or equivalent stable identifiers where available. A filename alone is not sufficient to identify a critical code, configuration, model, dataset, test result, or release baseline.

A material change to an approved artefact must follow the relevant change and approval process. The new version must identify what it replaces and preserve the prior approved version or its immutable reference. Minor editorial corrections may follow a lighter process if they do not change meaning, commitments, acceptance criteria, controls, or decisions; record the correction where auditability requires it.

## 7. Review and approval control

The artefact owner defines the required review and approval based on risk and the Authority and RACI standard. A controlled approval record identifies:
- the exact artefact and version;
- reviewer and approver identities/roles;
- review scope and criteria;
- outcome, rationale, findings, and conditions;
- date and any expiry or review trigger.

Review comments do not constitute approval unless explicitly recorded as such by the authorised approver. The author must resolve or disposition material comments before approval. Where independence is required, the reviewer must be competent and sufficiently independent of the work.

## 8. Evidence integrity and traceability

Evidence used to support a gate, acceptance, risk decision, or compliance claim must be:
- attributable to a source, producer, method, and date or execution context;
- linked to the relevant requirement, control, deliverable, and version;
- sufficiently complete to support the claim being made;
- protected against unauthorised alteration or deletion in proportion to its importance;
- retained for the required period and retrievable by authorised reviewers.

For test and execution evidence, record relevant tool/version, environment, configuration, inputs or data classification, result, exceptions, and logs or artefact references as applicable. Do not expose credentials, secrets, unnecessary personal data, or sensitive production information in evidence. Redact or securely reference restricted material rather than copying it into general project records.

Evidence reuse is permitted when scope and validity remain applicable. Record the source reference and the reason it remains valid; do not duplicate evidence or rerun unchanged tests merely to refresh timestamps.

## 9. Access, security, and privacy

Access must follow least privilege and need-to-know:
- assign access through managed groups where practical;
- separate read, edit, approve, administer, and external-sharing permissions where supported;
- review access at initiation, role changes, supplier changes, stage transitions, and closure;
- remove or reduce access promptly when no longer required;
- use approved secure channels for restricted or sensitive information;
- apply classification, encryption, retention, and data residency requirements defined by organisational policy.

Do not place secrets, private keys, access tokens, passwords, or production credentials in ordinary project documents or source control. Use approved secret-management systems. Personal data must have a defined purpose, lawful basis where applicable, minimisation, access restriction, and retention/disposal controls. AI services may receive project data only where explicitly approved for that data classification and use case.

## 10. Change, configuration, and baseline records

Project document control works with, but does not replace, configuration and change management.

- Identify approved scope, schedule, cost, quality, architecture, data, model, and release baselines as applicable.
- Maintain a record of material baseline changes, including request, impact assessment, authority, decision, effective version, and affected records.
- Link requirements, source code, build artefacts, tests, deployment packages, infrastructure configuration, datasets, and model versions where relevant.
- Record supplier artefact versions and provenance where they form part of a deliverable or operational dependency.
- Preserve enough history to reconstruct what was approved, built, tested, released, and accepted.

The applicable technical configuration-management process governs detailed branching, build, artifact signing, environment promotion, and deployment controls.

## 11. Registers and minimum project index

The PM maintains or links a lightweight index covering, as applicable:

| Register / record | Minimum purpose |
|---|---|
| Document / artefact index | Authoritative location, owner, status, version |
| Decision log | Material decisions, authority, rationale, conditions |
| Change log | Baseline changes and approval trail |
| Risk / issue / dependency registers | Current exposure, ownership, action, escalation |
| Action log | Commitment, owner, due date, status |
| Gate and approval records | Formal progression and release decisions |
| Acceptance register | Accepted deliverables and outstanding conditions |
| Evidence index | Evidence references, scope, validity, and related claims |
| Access / exception record | Material access grants, exceptions, and review where required |

Use existing tools and registers where they already satisfy the need. Do not create parallel registers solely to comply with this list.

## 12. Retention, archival, and disposal

Retention periods are determined by applicable law, regulation, contract, organisational records policy, litigation hold, and business need. This standard does not invent a universal retention period.

At closure:
- confirm the records to retain and the accountable records owner;
- transfer operationally required records to the receiving service or business owner;
- archive approved baselines, decisions, acceptance, assurance, and closure evidence;
- document outstanding retention, legal hold, supplier, and access obligations;
- dispose of records securely and lawfully when authorised and no longer required;
- record material disposal where required by policy.

No project participant may destroy records subject to an audit, investigation, legal hold, contractual obligation, or preservation instruction.

## 13. AI-generated and automated artefacts

Where AI or automated tools materially contribute to a deliverable or decision, record sufficient provenance for the use case, such as tool/model identity and version, relevant configuration, human reviewer, validation performed, and known limitations. Do not retain prompts or raw data indiscriminately; apply privacy, security, IP, and retention requirements. Human owners remain accountable for approval and use.

## 14. Non-conformance and recovery

Suspected loss, unauthorised alteration, disclosure, corruption, or misclassification of controlled records must be reported through the applicable incident process. The PM and record owner assess impact, preserve available evidence, restore from an authorised source where possible, identify affected decisions or gates, and escalate any invalidated approval. Reconstructed records must be labelled as reconstructed and must not be represented as original contemporaneous evidence.

## 15. Tailoring and assurance

Tailor metadata, review, access, and retention controls to project size, information classification, contractual obligations, and risk. Assurance should sample the records that support material decisions and obligations rather than inspect every working file. Any approved deviation must identify rationale, owner, compensating controls, and review trigger.

## 16. Related standards

- Master Project Management Framework
- Project Initiation Governance
- Project Integration Management
- Project Authority and RACI
- Project Gate and Approval Policy
- Scope, Schedule, Cost, Quality, Risk, and Resource Management standards
- Organisational information security, privacy, records management, configuration management, and retention policies

# Security, Privacy and Compliance Management

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Technical and control governance standard  
**Status:** Baseline  
**Applies to:** Software, IT, cloud, infrastructure, data, AI/ML, suppliers, and digital transformation projects

## 1. Purpose and boundaries

This standard establishes how security, privacy, and applicable compliance obligations are identified, integrated into project decisions, implemented, verified, and transferred to operational owners. It supports secure and privacy-aware delivery throughout the lifecycle.

It is a project governance standard, not legal advice, a substitute for specialist control-owner decisions, or a certification claim. Applicable laws, regulations, contracts, organisational policies, and designated control authorities take precedence. The project must identify which obligations apply in its actual jurisdictions and context.

## 2. Principles

- Identify obligations and threats early; apply protection by design and by default.
- Assign accountable owners for risks, controls, evidence, and exceptions.
- Use least privilege, secure defaults, data minimisation, and defence in depth.
- Integrate controls into architecture, procurement, development, testing, release, and operations.
- Assess residual risk explicitly; project approval cannot waive mandatory obligations.
- Preserve evidence tied to the relevant system, data, model, version, and environment.
- Respond promptly to incidents and material vulnerabilities through established procedures.
- Reuse enterprise security/privacy processes and avoid duplicate assurance structures.

## 3. Applicability and obligation discovery

During initiation and whenever material scope changes, identify:
- system purpose, users, data subjects, business processes, and deployment jurisdictions;
- data classifications, personal/sensitive data, critical services, and trust boundaries;
- applicable legal, regulatory, contractual, sector, customer, and internal policy obligations;
- security, privacy, safety, resilience, records, retention, and accessibility requirements;
- suppliers, subprocessors, cloud services, cross-border transfers, and third-party components;
- designated security, privacy, legal, compliance, risk, and service authorities.

Maintain an obligations/control map or link an authoritative enterprise register. Record applicability decisions and their rationale. Where applicability is uncertain or obligations conflict, obtain qualified advice and the designated authority's decision before affected work proceeds.

## 4. Governance and accountability

The Project Owner remains accountable for business decisions within authority. The PM integrates security/privacy/compliance activities into plans, dependencies, risks, gates, and status. Technical teams implement controls and provide evidence. Designated security, privacy, legal, compliance, data, and service owners define or approve matters within their remit.

Risk acceptance must be made by an authorised risk owner at the required level and state the specific system, data, version, environment, exposure, compensating controls, expiry/review date, and conditions. Acceptance of business risk does not waive mandatory legal, regulatory, contractual, or policy controls.

## 5. Security and privacy by design

At a level proportionate to impact, conduct threat modelling and privacy impact screening/assessment before material design commitments. Consider:
- assets, actors, trust boundaries, attack surfaces, abuse cases, and threat scenarios;
- identity, authentication, authorisation, privileged access, segregation, and auditability;
- data collection, purpose, minimisation, transparency, accuracy, access, sharing, and rights;
- encryption in transit/at rest, key management, secrets, and secure configuration;
- logging, monitoring, alerting, incident response, backup, recovery, and resilience;
- secure development, dependency/supply-chain integrity, vulnerability management, and patching;
- retention, deletion, anonymisation, legal holds, and data-subject request handling;
- supplier access, hosting, subprocessors, data locations, and exit/portability arrangements.

Document threats, privacy risks, required controls, owners, evidence, residual risks, and triggers for reassessment. Use approved organisational methods and specialist review where required.

## 6. Secure delivery and technical controls

Integrate appropriate controls into software, infrastructure, data, and AI/ML lifecycles. Controls may include:
- secure design and code review, static/dynamic analysis, and security testing;
- approved dependency sources, software composition analysis, licence and provenance checks;
- hardened configurations, vulnerability scanning, patching, and supported components;
- strong identity lifecycle, least privilege, privileged access controls, and periodic review;
- managed secrets, certificates, keys, and service identities; never place secrets in source or ordinary project documents;
- encryption and appropriate key custody;
- environment separation, restricted production access, and controlled promotion;
- tamper-evident audit records and monitoring for material events;
- secure backup, restoration, incident containment, and disaster recovery;
- supplier due diligence and ongoing assurance proportionate to access and criticality.

Define control objectives, implementation owners, verification method, evidence location, and any compensating control. A tool scan or checklist alone does not prove that a system is secure.

## 7. Privacy and data protection

Where personal data is involved, establish the purpose and lawful basis through qualified organisational processes; identify controller/processor roles where relevant; minimise collection and access; provide required transparency; assess data-subject rights and handling; control sharing and transfers; and define retention and secure disposal.

Use privacy impact assessments or equivalent when required by law or policy, or when processing presents material risk. Assess sensitive data, profiling, monitoring, automated decisions, children or vulnerable people, large-scale processing, and novel technologies as relevant. Do not use production personal data in development or testing unless specifically authorised with appropriate safeguards.

## 8. Compliance assurance and exceptions

Map obligations to controls, accountable owners, evidence, review frequency, and affected deliverables. Evidence may include policies, assessments, approvals, test results, supplier attestations, audit records, training, and operational monitoring. Validate the scope and limitations of third-party attestations; do not infer that a supplier certificate covers the project's use case.

A control exception request states the obligation/control, reason, scope, affected assets/data, risk assessment, compensating measures, accountable authority, duration, expiry, monitoring, and remediation plan. Mandatory obligations cannot be waived through this process. Escalate unresolved compliance interpretation to qualified counsel or the designated compliance authority.

## 9. Vulnerabilities and incidents

Handle vulnerabilities through the established security vulnerability process, including severity, exploitability, exposure, affected versions, owner, remediation or mitigation, deadlines, verification, and disclosure coordination. Do not expose sensitive vulnerability details in broadly accessible project records.

Suspected security/privacy incidents must be reported immediately through the organisation's incident route. Preserve evidence and follow containment, investigation, notification, and recovery directions from authorised incident leaders. Project status reporting does not replace incident response or legally required notification. The project coordinates dependencies and corrective actions without obstructing incident handling.

## 10. Gates, release, and operational transfer

Before relevant gates and releases, confirm:
- obligations and assessments are current for the exact scope/version and processing context;
- required controls are implemented and verified or have an authorised disposition;
- critical vulnerabilities, privacy risks, and exceptions have an approved treatment;
- production access, supplier access, logging, monitoring, response, backup, and recovery are ready;
- data flows, retention, deletion, and ownership are documented;
- operational security/privacy responsibilities and escalation routes are accepted;
- evidence is retained and accessible to authorised reviewers.

Transfer open risks, vulnerabilities, exceptions, monitoring, and remediation commitments to named operational owners during handover. A project gate does not itself grant production access or authorise a live service change.

## 11. Records, metrics, and tailoring

Use existing Risk, Issue, Change, Gate, and Document Control mechanisms. Retain obligation mappings, assessments, threat models, approvals, control evidence, exceptions, incidents references, and handover records in authorised repositories with appropriate access and retention.

Useful measures may include overdue critical remediation, age and expiry of exceptions, control verification coverage, incident trends, and completion of required assessments. Define sources and limitations; avoid metrics that reward superficial closure.

Tailor depth to data sensitivity, external exposure, criticality, scale, novelty, reversibility, and regulation. Low-risk work may use an existing standard control set and concise screening. High-impact, sensitive, regulated, safety-relevant, or AI-enabled processing requires specialist assessment and stronger independent assurance.

## 12. Related standards and references

- Master Project Management Framework; Project Integration Management
- Project Authority and RACI; Project Gate and Approval Policy
- Project Document Control; Change and Configuration Management
- Software Delivery Management; Architecture and Technical Decision Management
- Data Governance Management; Project Risk Management
- Applicable organisational security, privacy, incident response, supplier, records, and service policies
- Reference frameworks where relevant: ISO/IEC 27001, ISO/IEC 27701, NIST Cybersecurity Framework, NIST Privacy Framework, and OWASP guidance. References do not imply certification or conformance.

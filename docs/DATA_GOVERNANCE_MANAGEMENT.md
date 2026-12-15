# Data Governance Management

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Technical project management standard  
**Status:** Baseline  
**Applies to:** Data platforms, analytics, software products, integrations, AI/ML, migration, and digital transformation

## 1. Purpose and boundaries

This standard defines project-level governance for data ownership, quality, classification, lifecycle, lineage, access, sharing, retention, and responsible use. It ensures data is fit for its intended purpose and that accountability continues from acquisition through transformation, use, transfer, archival, and disposal.

It complements existing enterprise data policies and does not replace legal/privacy decisions, security controls, records management, or detailed database and data engineering procedures. Where an authoritative enterprise data governance process exists, projects use and link it rather than create a parallel regime.

## 2. Principles

- Treat data as an owned and governed asset, not an incidental technical by-product.
- Assign accountable business ownership and operational stewardship.
- Define fitness-for-purpose quality criteria before material use.
- Preserve provenance, meaning, lineage, and appropriate metadata.
- Classify data and apply access, sharing, retention, and protection accordingly.
- Minimise collection and copies; use data only for authorised purposes.
- Make data defects, limitations, and uncertainty visible to decision-makers.
- Govern datasets used for analytics and AI/ML throughout their lifecycle.
- Apply controls proportionate to sensitivity, criticality, scale, and intended use.

## 3. Data scope and ownership

Identify relevant data domains and assets, including operational records, customer/user data, reference and master data, event/log data, analytical datasets, documents, telemetry, derived features, model training/evaluation data, and externally sourced data.

For material assets, record:
- business data owner accountable for permitted use, meaning, and quality expectations;
- data steward responsible for definitions, metadata, quality rules, and issue coordination;
- technical custodian/platform owner responsible for storage, processing, access implementation, backup, and recovery;
- source system, authoritative status, consumers, interfaces, and lifecycle;
- classification, sensitivity, criticality, retention, and applicable restrictions.

Ownership must be accepted, not inferred from who operates a database or pipeline. Where no owner exists, escalate before material reliance or transfer.

## 4. Classification and permitted use

Apply the organisation's data classification scheme. If none exists, obtain an approved classification rather than inventing labels that conflict with policy. Consider personal, sensitive, confidential, commercially restricted, regulated, public, safety-critical, and security-relevant data.

For each material use, identify purpose, authorised users, permitted operations, source/collection authority, sharing recipients, location/transfer constraints, and restrictions on secondary use. Record provenance and licensing/contractual terms for third-party or open data. Do not assume publicly accessible data is unrestricted or suitable for reuse.

## 5. Data lifecycle management

Govern the lifecycle stages relevant to the project:
1. **Acquire or create:** establish source, purpose, authority, quality, licence, and collection minimisation.
2. **Ingest and validate:** verify schema, format, completeness, integrity, classification, and provenance.
3. **Store and protect:** apply approved locations, encryption, access controls, backup, and recovery.
4. **Transform and integrate:** document transformations, mappings, business rules, reconciliation, and lineage.
5. **Use and share:** enforce permitted purpose, access, quality limitations, and recipient controls.
6. **Retain and archive:** follow approved retention schedules, legal holds, and accessibility needs.
7. **Dispose or anonymise:** obtain authority, apply validated methods, and retain required disposal evidence.

Maintain lifecycle responsibilities across project closure and operational handover. Deletion or anonymisation must not defeat legal holds, statutory retention, audit obligations, or recovery requirements.

## 6. Data quality and fitness for purpose

Define quality dimensions appropriate to use, such as accuracy, completeness, validity, consistency, uniqueness, timeliness, integrity, representativeness, and fitness for purpose. Set thresholds or acceptance criteria for material datasets and critical fields.

A data quality rule should identify its definition, scope, calculation, source, frequency, owner, threshold, exception handling, and evidence. Profile and validate data at meaningful boundaries, including migration, ingestion, transformation, release, and model use.

Record defects with affected assets/periods, downstream consumers, severity, root cause where known, owner, remediation, workaround, and acceptance of residual limitation. Do not conceal missing, biased, stale, incomplete, or synthetic data limitations. A dataset passing technical schema checks is not necessarily accurate or appropriate for its intended use.

## 7. Metadata, lineage, and interoperability

Maintain metadata proportionate to risk and reuse, including business definitions, schema, units, format, source, owner, classification, quality status, refresh cadence, retention, and access conditions.

For material data flows, document lineage from source through ingestion, transformation, storage, publication, and consumption. Identify transformations, joins, filters, derivations, manual interventions, and version changes that may affect interpretation or reproducibility.

Define interface contracts and schema/version compatibility for shared datasets and APIs. Changes to definitions, identifiers, units, schema, or semantics are coordinated with consumers and controlled through Change and Configuration Management.

## 8. Access, sharing, and protection

Apply least privilege and role-based or attribute-based access as appropriate. Access must have an accountable approver, business purpose, scope, duration where temporary, and periodic review. Separate duties for sensitive or critical operations where warranted.

Before sharing data internally or externally, verify classification, purpose, authority, recipient, transfer method/location, contractual terms, privacy/security requirements, and onward-sharing restrictions. Use approved secure transfer and storage mechanisms. Avoid uncontrolled exports, shadow copies, embedded credentials, and unnecessary replication.

Data access and protection controls align with Security, Privacy and Compliance Management and applicable enterprise IAM, encryption, backup, and incident procedures.

## 9. Migration, master/reference data, and integration

For material migrations, define source-to-target mapping, ownership, data profiling, cleansing rules, reconciliation, exception handling, cutover, rollback, retention of source records, and acceptance thresholds. Preserve identifiers and relationships where required. Obtain business owner acceptance of migrated data quality and known exceptions.

For master/reference data, identify authoritative sources, stewardship, definition and change authority, matching rules, versioning, distribution, and conflict resolution. For integrations, define schema, semantics, frequency, error handling, lineage, security, and consumer responsibilities.

## 10. Analytics and AI/ML data governance

For analytics, establish dataset purpose, population/coverage, definitions, refresh cadence, quality caveats, access, and reproducibility. Distinguish observed facts, derived measures, estimates, and inferred attributes.

For AI/ML, govern training, validation, test, evaluation, and inference data separately as appropriate. Record provenance, rights/permissions, collection context, representativeness, known bias, labelling methods, contamination/leakage controls, sensitive attributes, retention, and permitted use. Ensure evaluation data is suitable and appropriately separated from training data where required.

Monitor material changes in source distributions, quality, representativeness, and data pipelines. Assign owners for drift investigation and remediation. Data governance does not replace model risk, AI safety, human oversight, or model approval controls.

## 11. Data incidents, exceptions, and change

Report suspected loss, unauthorised access, disclosure, corruption, or misuse through established security/privacy incident processes. Preserve relevant evidence and follow incident authority directions.

Exceptions to data quality, access, retention, or use requirements state the asset, purpose, scope, risk, controls, accountable owner, duration, expiry/review date, and remediation. Mandatory privacy, legal, contractual, and regulatory obligations cannot be waived.

Changes to data structures, sources, transformations, semantics, retention, access, or model datasets follow established change/configuration controls. Assess downstream impact and update lineage, metadata, interfaces, tests, and consumer communications.

## 12. Records, metrics, and tailoring

Use authoritative enterprise catalogues, metadata repositories, data quality tools, and registers where available. Project records should link to those sources rather than duplicate them. Under Project Document Control, retain key ownership, classification, lineage, quality, migration, access, approval, exception, and handover evidence.

Useful measures may include critical data assets with accepted owners, quality rule pass rates, unresolved high-impact data defects, lineage coverage for critical flows, access review completion, and overdue retention/disposal actions. Define scope and limitations; avoid treating catalogue completeness as proof of data fitness.

Tailor controls to sensitivity, criticality, volume, sharing, regulatory context, and downstream decisions. A low-risk temporary dataset may require concise ownership and disposal records; enterprise master data, regulated personal data, financial/safety-critical information, and AI/ML datasets require stronger stewardship, lineage, quality, access, and independent assurance.

## 13. Related standards

- Master Project Management Framework; Project Integration Management
- Project Authority and RACI; Project Gate and Approval Policy
- Project Document Control; Change and Configuration Management
- Software Delivery Management; Architecture and Technical Decision Management
- Security, Privacy and Compliance Management
- Scope, Quality, Risk, Resource, and Project Closure and Handover standards
- Applicable enterprise data, records, privacy, security, analytics, and AI/ML policies

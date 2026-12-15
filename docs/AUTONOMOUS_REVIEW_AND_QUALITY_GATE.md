# Autonomous Review and Quality Gate

## 1. Purpose

Ensure autonomous work is checked against objective acceptance criteria and supported by evidence. Self-review is useful but is not independent review.

## 2. Review sequence

1. **Pre-change review:** confirm scope, authority, baseline, dependencies, acceptance criteria and rollback.
2. **Implementation review:** inspect actual diff and changed artefacts for correctness, completeness, consistency and unintended changes.
3. **Verification:** run only checks required and authorised; record tools, versions, inputs and outputs where relevant.
4. **Independent review:** obtain a separate reviewer for material, high-risk, security-sensitive or policy-mandated work. A second reasoning pass by the same agent identity is not independent.
5. **Acceptance:** confirm mandatory criteria and approvals; otherwise mark BLOCKED or REVIEW_REQUIRED.

## 3. Evidence classification

- **VERIFIED:** directly checked against an identified source or reproducible result.
- **REPORTED:** stated by a person/system but not independently checked.
- **INFERRED:** reasoned from available facts; assumptions disclosed.
- **NOT_EXECUTED:** check was not run.
- **NOT_AVAILABLE:** evidence or access was unavailable.
- **FAILED:** check ran and did not pass.

Never convert NOT_EXECUTED or NOT_AVAILABLE into PASS. Static documentation review does not establish CI, build, runtime, deployment, security penetration or production success.

## 4. Quality dimensions

Review proportionately for alignment with approved objective/scope; accuracy, completeness and consistency; traceability to authoritative standards and decisions; compatibility with existing artefacts and links; security, privacy, data and AI governance impact; maintainability and recovery; evidence quality and honest limitations; unintended changes and duplicate controls.

## 5. Gate outcomes

- **PASS_SCOPED:** all criteria within explicitly reviewed scope passed; no claim about untested areas.
- **PASS_WITH_LIMITS:** scoped criteria passed with documented limitations that do not block stated use.
- **HOLD:** further evidence, approval or clarification is required.
- **BLOCKED:** material failure, missing mandatory control or unresolved conflict prevents acceptance.
- **NOT_REVIEWED:** review has not occurred.

State exact scope, candidate/version, evidence reviewed, checks performed/not performed, findings and remaining blockers. Avoid generic “fully approved” claims.

## 6. Independent review triggers

Independent review is required when mandated by project policy, for material baseline changes, security/privacy/compliance-sensitive changes, high-impact AI/model decisions, production release gates, or when the agent authors a change it is not authorised to accept. Record reviewer identity and conflict-of-interest status.

## 7. Findings and evidence reuse

Each material finding has an identifier, severity/materiality, evidence, impact, required disposition, owner and closure criteria. Do not reopen unaffected areas without reason. Reuse prior evidence only when candidate, environment, scope and validity conditions still match.

## 8. Completion gate

Close a work item only when acceptance criteria are met, mandatory independent review/approval is complete, evidence is linked, residual risks are accepted by the authorised person and the resulting GitHub state has been read back and verified.

# AI and Machine Learning Governance Management

**Framework:** Enterprise Project Management Framework 2.0  
**Document type:** Technical and responsible-AI governance standard  
**Status:** Baseline  
**Applies to:** AI-enabled products, machine learning, generative AI, automated decision support, AI agents, model services, and third-party AI capabilities

## 1. Purpose and boundaries

This standard establishes proportionate governance for proposing, acquiring, building, evaluating, deploying, monitoring, changing, and retiring AI/ML capabilities. It ensures that intended use, accountable ownership, data rights, model limitations, human oversight, security, privacy, safety, and operational controls are addressed throughout the lifecycle.

It applies whether a model is developed internally, adapted from an open model, procured as a service, embedded in a supplier product, or accessed through an API. It does not prescribe a particular model architecture or replace legal, privacy, security, safety, data, product, or regulatory authorities. It is not legal advice and does not assert certification or regulatory conformity.

## 2. Governing principles

- Define the problem and demonstrate why AI is appropriate; prefer a simpler non-AI solution where it meets the need with lower risk.
- Assign an accountable business owner and named technical/model and operational owners.
- Govern the complete system and use context, not only the model artifact.
- Assess impact based on intended use, affected people, scale, autonomy, reversibility, and foreseeable misuse.
- Establish data provenance, rights, quality, representativeness, and permitted use.
- Evaluate performance, robustness, security, privacy, fairness, explainability, and safety as relevant to the use case.
- Preserve meaningful human oversight and routes to challenge or correct consequential outcomes.
- Monitor deployed behaviour and change conditions; approval is not perpetual.
- Be transparent about model limitations and uncertainty; do not present generated output as verified fact without validation.
- Apply proportionate controls and reuse existing governance processes.

## 3. AI system inventory and classification

At intake and after material change, record an AI system/use-case profile:
- business purpose, intended users, affected individuals/groups, and decision context;
- system boundary, model/provider/version, components, tools, retrieval sources, data flows, and integrations;
- whether the system generates, recommends, classifies, predicts, ranks, or takes actions;
- degree of autonomy, human involvement, scale, exposure, and consequences of error;
- data categories, sources, rights, personal/sensitive data, and processing locations;
- foreseeable misuse, abuse cases, safety/security threats, and downstream reliance;
- applicable legal, regulatory, contractual, organisational, and sector requirements;
- accountable business owner, system owner, model owner, data owner, control owners, and operator.

Use the organisation's approved AI risk classification or impact assessment method. If none exists, obtain approval for a fit-for-purpose assessment approach before consequential use. Do not invent a classification and imply it is an official regulatory category.

## 4. Use-case approval and lifecycle gates

Before development, procurement, or material integration, establish:
- the problem, expected benefit, non-AI alternatives, and reason for selecting AI;
- intended use, prohibited use, users, affected parties, and operating context;
- impact and risk classification, mandatory obligations, and control owners;
- data feasibility, provenance, permissions, quality, and retention;
- measurable acceptance criteria, evaluation design, and failure thresholds;
- human oversight, escalation, fallback, and contestability arrangements;
- supplier/model constraints, costs, dependency, portability, and exit options.

Approval authorises only the stated scope and stage. Research, experimentation, sandbox use, pilot, production deployment, and autonomous operation are distinct permissions. Each must state permitted data, users, environment, duration, access, monitoring, and prohibited actions. A successful prototype does not establish production readiness.

## 5. Data and model provenance

Apply Data Governance Management and Security, Privacy and Compliance Management. For material datasets and models, retain:
- source, owner, collection context, licence/contractual rights, permitted purpose, and restrictions;
- data classification, lineage, transformations, labelling, quality, representativeness, and known limitations;
- training, validation, test, and evaluation dataset identities and separation controls;
- model family/version, provider, configuration, fine-tuning or adaptation details, and relevant dependencies;
- model cards, dataset documentation, evaluation records, and provenance references where available;
- restrictions on redistribution, extraction, retention, prompt logging, and onward use.

Do not assume publicly available data or an accessible model is free of rights, privacy, security, or use restrictions. Avoid training/evaluation leakage and document synthetic data limitations.

## 6. Design, security, privacy, and safety

Assess risks arising from the full system, including model behaviour, prompts, retrieval, tools, plugins, data pipelines, interfaces, users, and downstream actions. Depending on use, consider:
- inaccurate, fabricated, inconsistent, or unstable outputs;
- bias, disparate impact, exclusion, and inadequate representation;
- prompt injection, data exfiltration, insecure tool use, model extraction, and supply-chain threats;
- harmful content, unsafe recommendations, misuse, and foreseeable over-reliance;
- privacy leakage, memorisation, re-identification, and unauthorised processing;
- drift, distribution changes, feedback loops, and degraded performance;
- lack of explainability, contestability, auditability, or meaningful human control.

Define controls such as input/output validation, least-privilege tool access, sandboxing, content/data filtering, rate limits, human confirmation for consequential actions, monitoring, fallback, and kill-switch or disablement capability where appropriate. Security testing and red teaming should be risk-based and performed by competent people. No single benchmark or scan proves an AI system safe.

## 7. Evaluation and acceptance

Evaluation must reflect intended use and material failure modes. Define datasets, scenarios, baselines, metrics, thresholds, test conditions, and accountable evaluators before interpreting results.

Potential evaluation dimensions include task performance, calibration/uncertainty, robustness, fairness, privacy leakage, security, harmful output, reliability, latency, cost, accessibility, and human factors. Use representative and adversarial scenarios where warranted. Record subgroup or edge-case limitations where relevant and lawful.

Acceptance records the exact model/system version, configuration, intended-use boundary, evaluation evidence, known limitations, residual risks, required safeguards, authorised acceptor, and review conditions. A generic vendor score, benchmark result, or demonstration is not sufficient evidence for a materially different context.

## 8. Human oversight and transparency

Specify when a person must review, confirm, override, or be able to stop an AI-assisted process. Oversight must be practical: reviewers need appropriate competence, time, information, authority, and a route to escalate. Avoid nominal human approval that simply rubber-stamps outputs.

Inform users and affected people about AI involvement where required or material to informed use. Explain the system's purpose, limits, data use, human review, and routes for feedback or challenge in language appropriate to the audience. Do not claim a system is fully autonomous, unbiased, explainable, or accurate unless the claim is precisely defined and supported.

## 9. Deployment, monitoring, and change

Before release, confirm operational ownership, access boundaries, monitoring, incident response, version traceability, rollback/disablement, support, and data/model retention. Monitor signals appropriate to risk, such as quality, drift, error rates, harmful outputs, override rates, complaints, security events, latency, availability, and cost.

Define thresholds, review frequency, response owners, and actions for degraded performance. Material changes to model version, prompt, tools, retrieval corpus, data, configuration, user population, or intended use require impact assessment and may require re-evaluation and re-approval. Preserve the previous approved state and evidence. Stop or restrict use when safety, legal, security, privacy, or acceptance conditions are no longer met.

## 10. Third-party AI and supplier controls

Before use, assess provider identity, model/service terms, data handling, retention and training use, processing locations, subprocessors, security assurance, service continuity, model/version change notice, incident notification, intellectual property/licensing, audit evidence, and exit/portability.

Confirm contractual and technical controls match the project's actual data and use. A supplier's general assurance statement does not automatically cover the configured system or intended context. Record material provider dependencies and contingency options.

## 11. Records, incidents, and retirement

Maintain the AI system profile, approvals, assessments, data/model provenance, evaluation, limitations, human oversight design, supplier terms, release versions, monitoring, incidents, changes, and retirement decisions under Project Document Control.

Report suspected AI-related safety, privacy, security, or rights incidents through established incident routes. Preserve relevant inputs, outputs, versions, logs, and context subject to privacy and retention restrictions.

Retirement includes disabling interfaces and credentials, handling stored prompts/outputs and datasets, revoking supplier access, preserving required records, communicating user impact, and confirming successor or fallback arrangements.

## 12. Tailoring and related standards

Controls scale with impact, autonomy, exposure, affected population, data sensitivity, novelty, reversibility, and applicable obligations. Low-risk internal assistance may need a concise use-case profile and human review. High-impact or consequential systems require specialist assessment, stronger evaluation, independent assurance, explicit approval, and ongoing monitoring.

Related standards: Master Project Management Framework; Project Integration Management; Software Delivery Management; Architecture and Technical Decision Management; Security, Privacy and Compliance Management; Data Governance Management; Project Risk Management; Change and Configuration Management; Project Gate and Approval Policy; Project Document Control; Project Closure and Handover Management.

Reference material may include NIST AI Risk Management Framework, ISO/IEC 42001, and applicable regulator guidance. References do not imply certification or conformance.

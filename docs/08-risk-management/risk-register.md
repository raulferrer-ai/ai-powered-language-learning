# Educational AI Risk Register

**Status:** Initial qualitative register — owners and ratings require stakeholder validation  
**Last updated:** 15 December 2026

## 1. Scoring approach

This initial register uses qualitative priority (High, Medium, Low). It is not a formal risk assessment. Before pilot deployment, accountable stakeholders should score severity, likelihood, reach, detectability and reversibility, then assign owners and residual-risk acceptance.

## 2. Initial risk register

| ID | Risk | Potential impact | Initial priority | Proposed mitigation | Suggested owner |
|---|---|---|---|---|---|
| R-01 | Incorrect generated exercise or answer key | Learner learns incorrect language or loses trust | High | Deterministic checks, expert review, issue reporting and release gates | Educational quality lead |
| R-02 | Misaligned CEFR level | Frustration, poor learning progression or misleading feedback | High | Level rubric, expert review and level-specific benchmark | Curriculum lead |
| R-03 | Biased or stereotyped examples | Exclusion, harm or reduced relevance | High | Content audit, fairness testing and human review | Content/fairness lead |
| R-04 | Unequal model performance across language varieties | Some learners receive less accurate evaluation | High | Valid-answer sets, slice testing and appeal mechanism | AI quality lead |
| R-05 | Over-reliance on AI feedback | Learner accepts incorrect explanations or stops reasoning | Medium | Scaffolded hints, source grounding and teacher oversight | Product/education lead |
| R-06 | Learner data disclosed to model provider | Privacy and regulatory harm | High | Data minimisation, provider review, contractual controls and no unnecessary identifiers | Privacy/security lead |
| R-07 | Inappropriate content for minors | Distress or safeguarding incident | High | Bounded tutor, moderation, escalation and incident response | Safeguarding lead |
| R-08 | Prompt injection via retrieved content | Unsafe or manipulated model output | Medium | Treat retrieved text as untrusted data, isolate instructions and test adversarially | AI/engineering lead |
| R-09 | Adaptive feedback reinforces low expectations | Learner receives narrow or persistently easy practice | Medium | Transparent rules, exploration, teacher override and monitoring | Product lead |
| R-10 | Inaccessible activity format | Learners cannot participate equally | High | WCAG-informed design and assistive-technology testing | Accessibility lead |
| R-11 | Engagement mistaken for learning | Product scaled without educational benefit | High | Independent outcomes, comparison design and delayed retention | Research/evaluation lead |
| R-12 | Teacher workflow adds workload | Low adoption or reduced teaching time | Medium | Co-design, workflow observation and teacher time measurement | Product owner |
| R-13 | Model/provider change degrades quality | Regression in accuracy, cost or latency | Medium | Version pinning, regression suite and rollback | AI/engineering lead |
| R-14 | Copyright or licence restrictions on source material | Legal exposure and content withdrawal | High | Rights inventory, approved corpus and legal review | Content/legal lead |
| R-15 | Inappropriate automated grading | Unfair consequential decisions | High | Keep MVP formative; human decision-making for consequential assessment | Product/education lead |
| R-16 | Cost or latency makes product impractical | Poor user experience or unsustainable unit economics | Medium | Budget limits, caching, smaller models where suitable and static fallback | Engineering/product lead |

## 3. Risk treatment principles

- Prevent foreseeable harm through product design rather than relying only on disclaimers.
- Do not release a workflow with unresolved critical educational, safety, privacy or accessibility defects.
- Match human oversight to risk and potential impact.
- Keep an auditable record of decisions and mitigations.
- Reassess risk after changes to models, prompts, content sources, target ages or intended use.
- Provide an incident route that can disable a workflow or withdraw affected content.

## 4. Incident response outline

1. Receive and classify the report.
2. Protect learners and stop further exposure if severity warrants it.
3. Preserve only the evidence needed for investigation, with appropriate access controls.
4. Identify affected model, prompt, source and content versions.
5. Assess reach and potential learner impact.
6. Correct, withdraw or roll back the affected feature/content.
7. Notify relevant school, privacy, safeguarding or regulatory stakeholders where required.
8. Add a regression test and update the risk register.
9. Document closure and residual risk.

## 5. Pilot readiness checklist

- [ ] Intended use and excluded use are documented.
- [ ] Learner age range and safeguarding responsibilities are confirmed.
- [ ] Data-flow map, retention and deletion rules are approved.
- [ ] Provider and subprocessors have been assessed.
- [ ] Content rights and provenance are confirmed.
- [ ] Quality benchmark and release gates are operational.
- [ ] Fairness and accessibility tests are completed.
- [ ] Teacher review and learner reporting are available.
- [ ] Incident response and rollback are tested.
- [ ] Learning evaluation protocol is approved.
- [ ] Named owners accept residual risks.

## 6. Governance note

This register is a starting point for multidisciplinary review. It does not replace a Data Protection Impact Assessment, child-rights impact assessment, security threat model, accessibility audit or jurisdiction-specific legal assessment where those are required.

# Six-Month Reference Roadmap

**Status:** Proposed plan, not a historical activity log  
**Planning basis:** Six months from project approval  
**Last updated:** 15 December 2026

## 1. Purpose

This roadmap describes a realistic six-month sequence for moving from product concept to a bounded, evaluated prototype proposal. It is a planning model, not evidence that these activities have already taken place.

The plan assumes a small cross-functional team with access to educational content expertise, product design, engineering, privacy/security and a limited number of partner teachers or schools.

## 2. Roadmap overview

| Month | Focus | Main outputs | Decision gate |
|---|---|---|---|
| 1 | Discovery and product definition | User/stakeholder research plan, validated problem statement, product scope | Confirm target problem and users |
| 2 | Functional and learning design | User journeys, objectives, requirements, content model and assessment approach | Approve MVP specification |
| 3 | AI workflow prototype | Bounded generation, tutor and feedback workflows; initial benchmark | Demonstrate controlled output quality |
| 4 | Quality, fairness and safeguarding | Expert review process, fairness tests, privacy/security and accessibility assessment | Approve feasibility pilot readiness |
| 5 | Pilot and usability evaluation | Limited usability/feasibility evidence, issue log, operational metrics | Decide whether to proceed or redesign |
| 6 | Impact evaluation plan and product decision | Evaluation protocol, analysis plan, business/product recommendation and executive readout | Go / iterate / stop decision |

## 3. Month-by-month detail

### Month 1 — Discovery

**Objectives**
- Understand the learning problem and current teacher/learner workflows.
- Confirm the first market, curriculum, age range and language level.
- Identify available approved content and data constraints.

**Activities**
- Interview teachers, learners (with appropriate consent and safeguarding), content specialists and product stakeholders.
- Map existing practice and pain points.
- Review comparable learning workflows and relevant standards.
- Validate hypotheses from the product vision.

**Deliverables**
- Research plan and interview guide.
- Stakeholder map.
- Prioritised problem statement.
- Updated assumptions and product risks.

**Exit criteria**
- A specific learning problem is supported by discovery evidence.
- Target users and initial learning objectives are agreed.
- Unresolved assumptions are documented.

### Month 2 — Functional and pedagogical design

**Objectives**
- Define what the MVP does and does not do.
- Agree learning objectives, content standards and teacher controls.
- Define how progress and formative feedback should work.

**Activities**
- Create learner and teacher journeys.
- Write functional requirements and acceptance criteria.
- Map activity types to objectives and CEFR levels.
- Define answer models, rubrics and feedback patterns.
- Review accessibility and safeguarding needs.

**Deliverables**
- MVP functional specification.
- Learning objective catalogue.
- Content schema and review rubric.
- Initial measurement framework.

**Exit criteria**
- Product, educational and technical stakeholders agree on scope.
- High-risk requirements have owners and mitigations.

### Month 3 — AI workflow prototype

**Objectives**
- Test whether bounded AI workflows can produce useful candidate material.
- Demonstrate traceability and predictable failure behaviour.

**Activities**
- Implement or prototype one generation workflow and one guided feedback workflow.
- Add schema validation and deterministic answer checks.
- Use a small, approved reference corpus if RAG is required.
- Build a benchmark with expert-reviewed examples.
- Compare model/prompt alternatives against the same test set.

**Deliverables**
- Working proof of concept or interactive prototype.
- Versioned prompts and schemas.
- Initial evaluation report with defects and limitations.
- Cost and latency observations.

**Exit criteria**
- No unresolved critical defect in the tested release scope.
- Quality is assessed by qualified reviewers, not model self-evaluation alone.
- Failure and fallback paths are demonstrated.

### Month 4 — Responsible AI readiness

**Objectives**
- Assess educational quality, fairness, accessibility, privacy, security and safeguarding.

**Activities**
- Run content quality and fairness evaluations.
- Test language variants and ambiguous answers.
- Conduct accessibility testing with assistive technologies.
- Complete data-flow mapping and privacy/legal screening.
- Test prompt injection, out-of-scope requests and inappropriate output handling.
- Define teacher review and incident response.

**Deliverables**
- Quality and fairness report.
- Accessibility findings.
- Privacy/security and safeguarding action list.
- Updated risk register and release checklist.

**Exit criteria**
- Critical findings are resolved or the pilot is blocked.
- Residual risks have accountable owners and documented acceptance.

### Month 5 — Limited feasibility pilot

**Objectives**
- Understand whether learners and teachers can use the experience in a realistic setting.
- Observe workflow, trust, content defects and operational reliability.

**Activities**
- Run a limited, approved usability/feasibility study.
- Provide teacher onboarding and support.
- Collect baseline context and user feedback.
- Monitor content reports, latency, failures and review workload.
- Avoid broad efficacy claims from a small feasibility sample.

**Deliverables**
- Feasibility and usability report.
- Defect and incident analysis.
- Teacher workflow findings.
- Updated product backlog.

**Exit criteria**
- The experience is usable and operationally manageable.
- Serious safety, privacy, accessibility and quality issues are resolved.
- There is a justified next-step research question.

### Month 6 — Impact study preparation and product decision

**Objectives**
- Decide whether the product is ready for a larger controlled evaluation.
- Define how educational impact will be measured.

**Activities**
- Refine the theory of change and primary outcome.
- Select or validate assessment instruments.
- Obtain statistical advice for sample-size and study design.
- Define comparison condition, analysis plan and governance.
- Assess product value, cost and operational sustainability.
- Present findings, limitations and recommendation.

**Deliverables**
- Impact evaluation protocol.
- Product and technical roadmap.
- Updated risk and quality evidence.
- Executive decision presentation.

**Exit criteria**
- Go, iterate or stop decision is supported by documented evidence.
- Any future efficacy claim is tied to a defined study design.

## 4. Workstreams across all six months

| Workstream | Continuous responsibility |
|---|---|
| Product and user research | Validate needs, prioritise scope and manage stakeholder expectations |
| Educational design | Maintain objective alignment, content standards and teacher involvement |
| AI and engineering | Control workflows, version changes, reliability and cost |
| Quality and evaluation | Maintain benchmarks, review evidence and regression tests |
| Fairness and accessibility | Identify differential impact and remove barriers |
| Privacy, security and safeguarding | Maintain lawful, safe and age-appropriate operation |
| Change management | Support teacher understanding, training and feedback |

## 5. Dependencies

- Access to qualified curriculum and language reviewers.
- Rights-cleared educational content.
- Partner teachers and appropriate learner participation.
- Privacy, legal, security and safeguarding expertise.
- Assessment expertise and statistical support for impact evaluation.
- Clear product ownership and release authority.

## 6. Critical path

The critical path is not model integration. It is agreement on the learning objective, content quality standard, evaluation method and governance model. Building a prototype before these are defined risks producing a technically impressive demonstration with no reliable educational value.

## 7. Go / iterate / stop criteria

**Go to a larger evaluation when:**
- The target problem is validated.
- The MVP is usable by learners and teachers.
- Quality gates are met for the intended scope.
- No unresolved critical fairness, privacy, safety or accessibility issue remains.
- A credible impact study can be conducted.

**Iterate when:**
- The problem is real but usability, content quality or workflow issues remain addressable.
- Learning signals are promising but inconclusive.
- Costs or latency require redesign.

**Stop or materially re-scope when:**
- The product does not address a meaningful learning need.
- Quality cannot be maintained at acceptable cost.
- Risks to learners cannot be adequately mitigated.
- No credible method exists to measure educational value.

## 8. Planning caveat

The six-month duration is indicative. Actual timing depends on school calendars, procurement, ethics/consent processes, content rights, availability of reviewers and technical integration requirements. The roadmap should be re-baselined after discovery.

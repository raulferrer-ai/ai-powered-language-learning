# Product Assumptions and Open Decisions

**Status:** Working decision log — assumptions require discovery and stakeholder validation  
**Last updated:** 15 December 2026

## 1. Purpose

A credible product proposal distinguishes decisions from assumptions. This log prevents provisional choices from being mistaken for validated requirements or commitments.

## 2. Current working assumptions

| ID | Assumption | Why plausible | How to validate | Owner to involve |
|---|---|---|---|---|
| A-01 | Initial audience is secondary-school learners, approximately 13–18 | Bounded initial context | Teacher, learner, safeguarding and curriculum discovery | Product and education |
| A-02 | Initial subject is English as a foreign language | Focused language-learning MVP | Curriculum and market discovery | Product and editorial |
| A-03 | Initial proficiency range is A2–B2, with B1 as first worked example | Supports staged content design | Confirm target curriculum and assessment needs | English editorial |
| A-04 | Teachers need visibility and control over generated activities | Classroom use requires accountability | Teacher workflow research | Product and teaching |
| A-05 | Vocabulary and grammar are suitable first use cases | Narrow tasks are easier to constrain and validate | Compare educational value and generation reliability | Education and AI |
| A-06 | Rules-based adaptation is sufficient for an initial MVP | Easier to explain and audit | Prototype against teacher-defined progression rules | Product and engineering |
| A-07 | Bounded model calls are preferable to autonomous multi-agent orchestration | Reduces complexity and improves testability | Validate against end-to-end prototype requirements | Architecture |
| A-08 | Human review is required for uncertain or high-risk content | Model output is not authoritative | Define risk tiers and editorial capacity | Editorial and governance |

## 3. Decisions already proposed

| Decision | Proposal | Rationale | Revisit when |
|---|---|---|---|
| Product posture | Teacher-aware learning companion | Supports practice without replacing teaching | Discovery reveals a different primary user |
| AI role | Generate candidates and scaffold explanations | Keeps policy and approval outside the model | Evaluation demonstrates another safe role |
| Publication | Risk-based gates and human accountability | Prevents unreviewed content becoming trusted | Review capacity and risk policy are agreed |
| Assessment | Formative feedback in MVP | Avoids premature high-stakes automation | Assessment governance is established |
| Personalisation | Use relevant objective-level learning evidence | Limits data collection and opaque profiling | Evidence supports additional signals |
| Architecture | Application-owned workflow and provider adapter | Testability and vendor flexibility | Prototype reveals material constraints |
| Evidence | Separate usability, content quality and learning outcomes | Prevents engagement being misreported as efficacy | Study design is agreed |

## 4. Open product questions

### Users and workflow
- Who is the primary buyer and daily user: school, teacher, learner or family?
- Is the first deployment classroom-led, homework-led or individual practice?
- What teacher preparation or review workload is acceptable?
- Which editorial platforms and learning-management systems must integrate?

### Educational scope
- Which curriculum and regional requirements are in scope?
- Which CEFR descriptors and assessment framework will be used?
- Which exercise types offer greatest educational value for the first release?
- What content should be authored by editors versus generated from approved templates?

### AI and operations
- Which model configurations meet quality, privacy, latency and cost requirements?
- Is retrieval necessary for each use case, and what content rights permit it?
- What percentage of candidates can be reviewed by sampling versus mandatory approval?
- What fallback experience is acceptable when AI is unavailable?

### Governance
- What is the actual age range and deployment geography?
- What privacy, child-safeguarding, accessibility and AI regulatory assessments apply?
- Who is accountable for approving content, model changes and incidents?
- What retention and deletion periods are required?

### Evidence
- What is the single primary learning outcome for the first pilot?
- Which independent assessment can measure it?
- What comparison condition is educationally fair and operationally feasible?
- What sample size and duration are required, based on a power analysis?

## 5. First discovery activities

1. Interview a cross-section of teachers and English-language editors.
2. Map one lesson objective to current preparation, practice and feedback workflows.
3. Review representative approved content and identify rights/metadata gaps.
4. Have qualified reviewers assess the B1 examples in this repository.
5. Prototype one generation workflow with synthetic data.
6. Establish a benchmark before comparing model configurations.
7. Review privacy, accessibility and safeguarding constraints before involving minors.
8. Agree the primary learning outcome and feasible pilot design.

## 6. Decision record format

For each material decision, record decision ID and date, context, options considered, decision and rationale, evidence available and missing, consequences and risks, accountable owner, and review trigger.

Do not backdate decisions. Update this log when actual discovery or prototype evidence becomes available.

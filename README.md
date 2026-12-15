# AI-Powered Language Learning

**A product concept for responsible, measurable AI-supported language learning.**

This repository documents the design of an AI-supported language-learning product for secondary-school learners. It explores how generative AI can support vocabulary and grammar practice, personalised feedback and guided tutoring while maintaining educational quality, fairness, privacy and measurable learning outcomes.

> **Project status:** Concept and design work in progress. This repository is a product-design case study, not a released application or a report of completed user research or learning trials.

## The product in one sentence

A teacher-aware language-learning companion that creates and adapts short English-learning activities for learners aged approximately 13–18 (CEFR A2–B2), using curriculum-aligned constraints, explicit validation and human oversight.

## Why this project exists

Generative AI makes it easy to produce learning content, but fluent output is not necessarily correct, level-appropriate, inclusive or educationally effective. An educational product therefore needs more than an LLM integration. It needs a controlled learning design, quality assurance, fairness safeguards and a credible evaluation model.

This project investigates three questions:

1. **Educational quality:** How can generated learning materials be checked for linguistic accuracy, pedagogical value and CEFR-level suitability?
2. **Bias and fairness:** How can the product reduce stereotyping, unequal performance and accessibility barriers, and detect when safeguards are insufficient?
3. **Educational impact:** How can we distinguish genuine learning gains from engagement, usage or novelty effects?

## Product pillars

- **Practice generation:** constrained exercises for vocabulary, collocations, phrasal verbs and grammar.
- **Adaptive practice:** recommendations based on demonstrated mastery, learner goals and teacher-defined parameters.
- **Guided AI tutor:** scaffolded explanations and hints that encourage learner reasoning rather than simply giving answers.
- **Feedback and assessment:** formative feedback, transparent explanations and progress evidence; no autonomous high-stakes decisions.

## Documentation map

| Area | Purpose |
|---|---|
| [Product vision](docs/01-product-vision/product-vision.md) | Problem, users, value proposition, scope and assumptions |
| [Functional requirements](docs/03-functional-requirements/functional-requirements.md) | User journeys, capabilities and acceptance criteria |
| [AI solution design](docs/04-ai-solution-design/ai-solution-design.md) | Conceptual architecture, AI workflow and controls |
| [Educational quality](docs/05-educational-quality/quality-framework.md) | Content standards, validation and quality gates |
| [Bias and fairness](docs/06-bias-and-fairness/fairness-framework.md) | Risks, safeguards and fairness evaluation |
| [Learning impact](docs/07-learning-impact/impact-measurement.md) | Outcomes, metrics and evaluation design |
| [Risk register](docs/08-risk-management/risk-register.md) | Product, educational, technical and operational risks |
| [Six-month roadmap](docs/09-roadmap/six-month-roadmap.md) | Proposed sequence of work and decision gates |
| [Reference architecture](docs/10-architecture/reference-architecture.md) | Components, generation sequence, state model and failure handling |
| [B1 example activities](docs/11-b1-exercise-examples/example-activity-pack.md) | Worked phrasal-verb, collocation and vocabulary examples |
| [Quality evaluation protocol](docs/12-evaluation/quality-evaluation-protocol.md) | Benchmark, reviewer rubric, automated checks and release gates |
| [Assumptions and open decisions](docs/13-product-decisions/assumptions-and-open-decisions.md) | Product hypotheses, proposed decisions and discovery questions |
| [Functional prototype](prototype/README.md) | Local B1 exercise generation, validation, human review and answer feedback |

## Design principles

1. **Pedagogy before technology.** Start with learning objectives and learner needs; select AI capabilities only where they add value.
2. **Constrained generation.** Use explicit learning objectives, level descriptors, approved source material and output schemas.
3. **Evidence over fluency.** Evaluate correctness and learning value, not whether an answer merely sounds convincing.
4. **Human accountability.** Teachers retain control over classroom use and consequential decisions.
5. **Privacy by design.** Minimise personal data, especially because the intended context may involve minors.
6. **Inclusive by design.** Consider accessibility, language background and diverse learner contexts from the outset.
7. **Measurable outcomes.** Separate engagement metrics from evidence of learning.
8. **Transparent limitations.** Communicate uncertainty and provide safe fallback behaviour.

## Scope and status

The initial concept focuses on English as a foreign language for learners approximately 13–18 years old at CEFR A2–B2. These are working assumptions to be validated with educators and learners. The MVP is deliberately narrow: vocabulary and grammar practice, formative feedback and a bounded tutor experience.

No claim is made that the proposed product has been implemented, validated with users or shown to improve learning. Proposed metrics and thresholds in this repository are design proposals until tested.

## Six-month reference plan

The roadmap describes a proposed six-month development and validation programme. It is a forward-looking plan, not a claim that the project began six months before this repository was created. Git history and document dates are kept accurate.

## How to read this case study

The documents distinguish:
- **Known context:** established design constraints or generally accepted product considerations.
- **Hypotheses:** assumptions requiring discovery or validation.
- **Proposals:** recommended product or evaluation decisions.
- **Evidence:** findings that may only be added after actual research, testing or measurement.

## License and use

Unless otherwise stated, documentation is provided for portfolio and discussion purposes. It does not contain Sanoma confidential information and is not an official Sanoma product proposal.

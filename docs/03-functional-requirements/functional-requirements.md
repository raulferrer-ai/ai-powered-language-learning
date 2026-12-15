# Functional Requirements

**Status:** Draft for product discovery  
**Last updated:** 15 December 2026

## 1. Purpose

This document translates the product vision into observable user-facing capabilities and acceptance criteria. Requirements are proposals and must be refined with learners, teachers, curriculum specialists, accessibility experts and platform stakeholders.

## 2. Actors and permissions

| Actor | Core permissions | Restrictions |
|---|---|---|
| Learner | Complete assigned activities, request hints, view own progress | Cannot change answer keys, curriculum rules or another learner's data |
| Teacher | Create/assign activities, review learner work, view permitted class summaries | Cannot access data outside assigned classes |
| Content reviewer | Review, approve, reject and annotate content | No access to unnecessary learner-identifiable data |
| Administrator | Configure institution-level settings and access controls | Privileged actions must be logged |
| AI service | Generate candidate content and feedback within approved workflows | No independent account, grading or progression decisions |

## 3. Core learner journey

1. Learner authenticates through the institution-approved mechanism.
2. Learner sees assigned activities and a clear explanation of the learning objective.
3. Learner starts an activity and receives one question at a time.
4. Learner submits an answer.
5. Deterministic validation checks the answer where possible; an LLM may assist only in explicitly permitted cases.
6. The learner receives feedback with an explanation and optional hint.
7. The learner can retry or continue.
8. Progress is recorded with the minimum data required.

## 4. Functional requirements

### FR-01 — Learning objective selection

The system shall associate each activity with a defined language-learning objective.

**Acceptance criteria**
- Every activity has an objective identifier, skill/topic, CEFR target, language and version.
- Learners can see a plain-language objective before starting.
- An activity cannot be published without a valid objective.
- The system does not infer a learner's CEFR level solely from one answer.

### FR-02 — Exercise generation

The system shall generate candidate exercises from approved templates and explicit constraints.

**Acceptance criteria**
- The request includes topic, objective, target level, exercise type, language, difficulty constraints and content policy.
- The model returns a structured candidate, not unrestricted prose.
- Required fields and schema are validated.
- The candidate is checked against the answer model and quality rules before publication.
- Invalid or low-confidence candidates are rejected or sent for human review.
- The system can fall back to a previously approved item if generation fails.

### FR-03 — Exercise delivery

The system shall present approved exercises in an accessible, consistent interface.

**Acceptance criteria**
- Instructions are available in clear language.
- Controls are keyboard-operable and screen-reader compatible.
- Colour is not the only carrier of meaning.
- Learners can review the question and relevant instructions.
- Time limits are not imposed by default.

### FR-04 — Answer validation

The system shall evaluate learner answers using the most deterministic method appropriate to the exercise.

**Acceptance criteria**
- Exact-match and normalised-match checks are used for closed-form questions where appropriate.
- Accepted alternatives are defined in the answer model.
- Free-text evaluation uses a rubric and is labelled formative.
- The system does not present uncertain AI judgements as objective facts.
- Learners can flag feedback they believe is incorrect.

### FR-05 — Formative feedback

The system shall provide feedback that supports understanding.

**Acceptance criteria**
- Feedback identifies the relevant issue and explains the underlying rule.
- The tutor can provide a hint before revealing a full explanation.
- Feedback is appropriate to the target level.
- The system avoids shaming, labelling or discouraging language.
- The learner can request a simpler explanation or an example.

### FR-06 — Guided tutor

The system shall answer learner questions within the current learning objective and approved knowledge boundary.

**Acceptance criteria**
- The tutor identifies the current objective and relevant activity context.
- Responses are constrained to the approved learning scope.
- The tutor encourages reasoning and hints rather than automatically completing the task.
- Out-of-scope requests receive a clear boundary response.
- The tutor does not request unnecessary personal information.
- Unsafe or uncertain responses are blocked, escalated or replaced with a safe fallback.

### FR-07 — Adaptive recommendation

The system shall recommend subsequent practice based on relevant evidence of learning.

**Acceptance criteria**
- Recommendations use objective-level performance and recency, not opaque personality or demographic inference.
- The learner can see why an activity is recommended.
- Teachers can override or disable adaptive recommendations.
- The system avoids repeatedly exposing learners to only one narrow content theme.
- Insufficient evidence results in a neutral recommendation or a short diagnostic, not a confident learner label.

### FR-08 — Teacher assignment and review

The system shall allow teachers to assign approved activities and inspect learner progress.

**Acceptance criteria**
- Teachers can select objectives, levels and activity sets.
- Teachers can preview activities before assignment.
- Teachers can review learner responses and feedback where permitted.
- Class summaries are aggregated where individual detail is not necessary.
- Teacher actions and content approvals are auditable.

### FR-09 — Progress reporting

The system shall show progress by learning objective.

**Acceptance criteria**
- Reports distinguish practice completion from demonstrated mastery.
- The interface displays sample size and date range where relevant.
- A single score is not represented as a definitive measure of language proficiency.
- Learners can understand their next recommended step.
- Teachers can identify objectives that may need further instruction.

### FR-10 — Content issue reporting

The system shall allow learners and teachers to report incorrect, biased, confusing or inaccessible content.

**Acceptance criteria**
- A report can be submitted without requiring the learner to write a long explanation.
- Reports are linked to a content version and model/prompt version where applicable.
- High-severity reports trigger review and, where necessary, temporary withdrawal of the affected item.
- Reporter identity is visible only to authorised roles.

### FR-11 — Privacy and account controls

The system shall apply data minimisation and role-based access.

**Acceptance criteria**
- Only data necessary for the learning purpose is collected.
- Learner data is not used to train external models by default.
- Retention and deletion rules are defined before deployment.
- Data access is restricted by role and institution.
- Personal data is not included in prompts unless strictly necessary and approved.
- Applicable parental/guardian, school and learner rights are assessed for the deployment context.

### FR-12 — Accessibility

The product shall be designed and tested against WCAG 2.2 AA as a target baseline, with applicable native-platform requirements assessed separately.

**Acceptance criteria**
- Core flows support keyboard navigation.
- Focus order and focus visibility are clear.
- Text contrast and scalable text are tested.
- Screen-reader labels and semantic structure are provided.
- Error states are explained in text.
- Alternative interaction modes are available where an activity format creates a barrier.

## 5. Non-functional requirements

| ID | Requirement | Proposed verification |
|---|---|---|
| NFR-01 | Reliability | Monitor availability, error rate and recovery |
| NFR-02 | Performance | Define latency SLOs after prototype measurement |
| NFR-03 | Security | Threat modelling, access-control tests and security review |
| NFR-04 | Privacy | Data-flow inventory, DPIA screening and retention review |
| NFR-05 | Accessibility | Manual and automated WCAG testing with assistive technology |
| NFR-06 | Explainability | Expose learning objective and rationale for recommendations |
| NFR-07 | Observability | Record model/prompt/content versions and outcome metrics without unnecessary personal data |
| NFR-08 | Portability | Keep the product orchestration layer provider-agnostic |
| NFR-09 | Cost control | Measure token usage and cost per completed learning activity |
| NFR-10 | Maintainability | Version prompts, schemas, rubrics and evaluation datasets |

## 6. User stories

### Learner — Understand a mistake

As a learner, I want an explanation of why my answer is incorrect so that I can understand the language rule and try again.

**Definition of done**
- Feedback identifies the relevant concept.
- An example is provided at an appropriate level.
- The learner can request a hint or retry.
- The explanation has passed the relevant quality checks.

### Teacher — Review generated material

As a teacher, I want to preview an activity before assigning it so that I can verify its suitability for my class.

**Definition of done**
- The activity shows its objective, level, instructions and answer model.
- The teacher can approve, reject or request revision.
- The review decision is recorded with a content version.

### Content specialist — Inspect quality evidence

As a content specialist, I want to see the validation results for a generated exercise so that I can make an informed approval decision.

**Definition of done**
- The candidate has a traceable source, template, prompt and model version.
- Automated checks and their outcomes are visible.
- Human review status is explicit.
- Failed checks cannot be hidden by an overall average score.

### Learner — Receive a fair recommendation

As a learner, I want recommendations based on what I have practised and learned, rather than assumptions about who I am.

**Definition of done**
- Recommendation factors are limited to relevant learning evidence and learner-selected goals.
- The reason for the recommendation is visible.
- The learner can choose another activity.
- Fairness monitoring can identify material differences in recommendation quality.

## 7. Out of scope for the MVP

- Automated high-stakes grading or placement.
- Emotion recognition, attention scoring or biometric inference.
- Personality profiling.
- Open-ended social chatbot functionality.
- Unreviewed publication of generated content.
- Training foundation models on identifiable learner interactions.
- Claims of CEFR certification based solely on product activity.

## 8. Open decisions

1. Which curriculum and market provide the first content baseline?
2. Will teachers author activities, select from a library, or both?
3. Which LMS and identity integrations are required for the pilot?
4. Which answer types can be evaluated deterministically?
5. What is the minimum evidence required before adaptive recommendations are enabled?
6. Which accessibility testing participants and assistive technologies are in scope?

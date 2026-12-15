# Educational Content Quality Framework

**Status:** Proposed framework — thresholds require expert calibration  
**Last updated:** 15 December 2026

## 1. Purpose

This framework defines how AI-generated language-learning material should be assessed before learners see it. Fluency and plausibility are not sufficient. Content must be correct, aligned to an objective, appropriate to the learner's level, pedagogically useful, inclusive and accessible.

## 2. Quality dimensions

| Dimension | Core question | Example evidence |
|---|---|---|
| Linguistic accuracy | Is the language correct and natural in the intended context? | Expert review, trusted reference comparison |
| Answer validity | Is the answer key correct, complete and unambiguous? | Deterministic checks and independent review |
| Objective alignment | Does the item practise the intended learning objective? | Curriculum/content specialist review |
| CEFR suitability | Are vocabulary, syntax, instructions and cognitive demands appropriate? | CEFR-informed rubric and expert judgement |
| Pedagogical value | Does the activity support meaningful practice and feedback? | Pedagogical rubric and learner testing |
| Clarity | Can the learner understand what is being asked? | Usability testing and ambiguity review |
| Inclusion and representation | Does content avoid stereotypes and unnecessary cultural assumptions? | Fairness review and content audit |
| Accessibility | Can learners with different access needs use the activity? | WCAG-informed review and assistive-technology testing |
| Safety | Is content suitable for the intended age and learning context? | Policy checks and human review |

## 3. Content lifecycle

```mermaid
flowchart LR
    A[Learning objective] --> B[Constrained generation]
    B --> C[Schema validation]
    C --> D[Automated checks]
    D --> E[Expert review by risk]
    E --> F[Approved content library]
    F --> G[Classroom or learner use]
    G --> H[Feedback and issue reports]
    H --> I[Review and version update]
    I --> F
```

No generated item should be published merely because it passed schema validation or received a high model confidence score.

## 4. Generation contract

Every candidate item should specify:
- Unique candidate ID and version.
- Learning objective ID and version.
- Target language and CEFR level.
- Skill/topic and activity type.
- Learner-facing instruction.
- Item content and answer model.
- Explanation and feedback.
- Accepted alternatives, where relevant.
- Approved source references, if used.
- Generation model and prompt version.
- Validation and review status.

## 5. Automated checks

Automated checks should include:

### Structural checks
- Schema and required-field validation.
- Field length and character constraints.
- Valid option count and unique options.
- Exactly one correct answer where the item type requires it.
- No missing or contradictory answer metadata.

### Linguistic and item checks
- Answer key matches the intended rule.
- Distractors are plausible but not also correct.
- Sentence context supports the intended answer.
- No accidental clues from option length or grammar.
- Instructions are consistent with the exercise type.
- Explanation supports the answer and does not introduce a new error.

### Policy checks
- Age-appropriate content.
- No disallowed personal-data request.
- No harmful stereotypes or degrading language.
- No unapproved copyrighted passage reproduction.
- No unsupported claim of curriculum or source alignment.

Automated checks are screening tools. They cannot fully establish pedagogical quality or fairness.

## 6. Human review model

Use risk-based review.

| Risk level | Example | Review approach |
|---|---|---|
| Low | Recombination of a previously approved template and validated item | Automated checks plus sampled expert audit |
| Medium | New generated item for an established objective | Automated checks plus expert sampling or approval according to pilot policy |
| High | New assessment rubric, sensitive topic, uncertain answer or material learner consequence | Mandatory qualified human review before use |

The product owner and educational content lead must define the final risk classification. The table is a starting proposal.

### Reviewer checklist

- Is the item correct and natural?
- Is there exactly one defensible answer, or are accepted alternatives documented?
- Does the item assess the stated objective?
- Is the language appropriate for the target level?
- Is the explanation accurate and understandable?
- Are cultural assumptions and examples appropriate?
- Could the item disadvantage a learner for reasons unrelated to the target skill?
- Is the item accessible in its presentation and interaction?
- Is the source and rights status clear?
- Should the item be approved, revised or rejected?

## 7. Evaluation dataset

Build a versioned benchmark set containing:
- Representative objectives across the intended CEFR range.
- Different activity types.
- Common learner misconceptions.
- Valid alternative answers.
- Ambiguous and intentionally invalid examples.
- Inclusion and fairness test cases.
- Adversarial and out-of-scope prompts.

Each benchmark item should have a documented reference answer and review rationale. Reviewers should work independently on a subset to measure agreement and identify ambiguous rubric definitions.

Do not use the same examples exclusively for prompt tuning and final evaluation. Maintain a held-out test set.

## 8. Proposed metrics

| Metric | Definition | Use |
|---|---|---|
| Critical error rate | Share of evaluated items with a material linguistic, answer-key or safety error | Release blocker |
| Answer-key validity | Share of items whose answer model is independently confirmed | Core quality measure |
| Objective alignment | Expert rating of alignment to intended objective | Curriculum quality |
| Level appropriateness | Expert rating against target CEFR descriptor and learner demand | Level control |
| Ambiguity rate | Share of items with multiple unintended defensible interpretations | Item quality |
| Explanation correctness | Share of feedback explanations judged accurate | Tutor/feedback quality |
| Reviewer agreement | Agreement between qualified reviewers on defined rubric dimensions | Rubric reliability |
| Rejection rate | Share of candidates rejected by automated or human gates | Operational diagnostic |
| Learner-reported issue rate | Confirmed content issues per 1,000 learner exposures | Production monitoring |

### Threshold policy

Do not invent universal thresholds. Establish thresholds with curriculum specialists using a baseline dataset, reviewer agreement analysis and the consequences of errors. For critical error categories, the acceptable release threshold may be zero observed failures in the tested release suite, while acknowledging that testing cannot prove zero risk in production.

## 9. Model and prompt regression

For each release:
1. Freeze a benchmark dataset and rubric version.
2. Record model, prompt, schema and retrieval versions.
3. Run all automated and human-scored tests.
4. Compare with the previous approved baseline.
5. Investigate regressions by objective, level, exercise type and relevant fairness slices.
6. Block release for unresolved critical regressions.
7. Record the decision and responsible approver.

## 10. Production feedback loop

- Provide learner and teacher content-reporting controls.
- Triage reports by severity and potential reach.
- Withdraw or disable material with a credible critical defect.
- Identify related items generated from the same template or prompt version.
- Correct the source, prompt, rule or review process.
- Add the incident to the regression dataset.
- Communicate corrections to affected teachers where appropriate.

## 11. Governance and accountability

| Role | Accountability |
|---|---|
| Product owner | Scope, release decision and user value |
| Educational content lead | Learning objectives, content standards and expert review |
| AI/engineering lead | Model integration, technical controls and observability |
| Privacy/security lead | Data processing, access, retention and security controls |
| Accessibility specialist | Accessibility criteria and testing |
| Teacher representative | Classroom suitability and practical workflow |
| Quality owner | Benchmark, defect triage and release evidence |

One person may hold multiple roles in a small team, but responsibilities must remain explicit.

## 12. Limitations

- CEFR descriptors guide language proficiency but do not automatically validate every exercise.
- Automated language metrics may miss context, pragmatics and legitimate variation.
- Model-as-judge evaluations can share the same weaknesses as the model being evaluated.
- Expert review is valuable but can vary; rubrics and calibration are necessary.
- A high quality score on a benchmark does not guarantee quality for every learner or context.

## 13. Release checklist

- [ ] Learning objective and level are defined.
- [ ] Content rights and source provenance are confirmed.
- [ ] Schema and deterministic checks pass.
- [ ] Answer model is independently validated.
- [ ] Linguistic and pedagogical review is complete at the required risk level.
- [ ] Fairness and accessibility checks are complete.
- [ ] Safety review is complete.
- [ ] Model, prompt, schema and content versions are recorded.
- [ ] Monitoring and rollback are available.
- [ ] Named owner approves release.

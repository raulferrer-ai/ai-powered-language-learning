# Measuring Educational Impact

**Status:** Proposed evaluation framework — no impact results claimed  
**Last updated:** 15 December 2026

## 1. Purpose

The product must demonstrate whether it helps learners improve, for whom, under what conditions and at what cost. Usage, satisfaction and time spent are useful product signals, but they are not evidence of learning by themselves.

This framework separates learning outcomes, learning processes, user experience, equity and operational performance.

## 2. Theory of change

```mermaid
flowchart TD
    A[Inputs: curriculum, approved content, teacher expertise, AI capability] --> B[Activities: targeted practice, hints, feedback, adaptive recommendations]
    B --> C[Near-term outcomes: more relevant practice, better error understanding]
    C --> D[Learning outcomes: improved vocabulary/grammar knowledge and retention]
    D --> E[Longer-term outcomes: transfer to new contexts and learner autonomy]
    F[Teacher oversight, quality controls, accessibility and fairness] --> B
    F --> C
```

This is a hypothesis model. Each causal link requires evidence.

## 3. Outcome hierarchy

| Level | Example | Interpretation |
|---|---|---|
| Activity | Exercises started and completed | Exposure and usage |
| Experience | Learner reports feedback is understandable | Perceived usefulness |
| Immediate learning | Better performance on a post-practice assessment | Short-term acquisition |
| Retention | Performance on a delayed assessment | Persistence of learning |
| Transfer | Correct use in unfamiliar contexts | Generalisation |
| Classroom impact | Teacher reports improved ability to target instruction | Practical educational value |

## 4. North Star outcome

**Proposed North Star:** improvement in demonstrated mastery of the targeted learning objective, measured using an assessment that is not identical to the practice items.

A useful primary outcome should:
- Map to the defined learning objective.
- Be measured before and after the intervention.
- Use parallel or independently developed items where possible.
- Include delayed measurement for retention.
- Be scored consistently and, where possible, by assessors unaware of treatment assignment.
- Be interpreted with baseline proficiency and missing-data patterns.

## 5. Metric framework

### Learning outcomes

| Metric | Definition | Measurement |
|---|---|---|
| Objective mastery gain | Change in score on an objective-aligned assessment | Pre/post parallel assessment |
| Delayed retention | Performance after a pre-defined delay | Delayed assessment |
| Transfer | Performance on novel examples or contexts | Transfer task |
| Error recurrence | Frequency of previously targeted misconceptions | Longitudinal response analysis |
| Feedback uptake | Whether learners can answer a follow-up item after feedback | Immediate follow-up task |

### Experience and adoption

| Metric | Definition | Use |
|---|---|---|
| Activity completion | Completed activities / started activities | Workflow friction |
| Feedback helpfulness | Learner rating plus qualitative explanation | Feedback usability |
| Teacher preparation time | Time spent preparing comparable practice | Teacher value |
| Teacher trust | Teacher-reported confidence and reasons | Adoption and governance |
| Return use | Repeat use over a defined period | Engagement, not learning proof |

### Quality and fairness

- Content defect rate per 1,000 learner exposures.
- Confirmed answer-key error rate.
- Feedback appeal and correction rate.
- Quality differences by CEFR level and exercise type.
- Accessibility task completion and reported barriers.
- Fairness metrics defined for the specific decision being evaluated.

### Operational measures

- Availability and failure rate.
- AI response latency.
- Fallback frequency.
- Cost per completed activity.
- Human review time and queue size.
- Incident rate and time to resolution.

## 6. Evaluation design

### Stage 1 — Formative usability

**Question:** Can learners and teachers understand and use the proposed experience?

- Conduct moderated usability sessions with appropriate consent and safeguarding.
- Include a range of language proficiency and accessibility needs.
- Observe task completion, confusion and help-seeking.
- Do not claim learning efficacy from usability sessions.

### Stage 2 — Content and feedback validation

**Question:** Are the generated activities and feedback educationally acceptable?

- Compare generated items with expert-authored or expert-reviewed references.
- Use blinded reviewers where feasible.
- Record agreement, disagreement and adjudication.
- Evaluate different objectives, levels and item types.
- Build a regression benchmark from reviewed cases.

### Stage 3 — Feasibility pilot

**Question:** Can the product be used safely and reliably in a realistic learning context?

- Start with a limited number of classes or cohorts.
- Define teacher onboarding and support.
- Monitor content issues, accessibility, safety and operational reliability.
- Collect baseline and outcome measures.
- Treat results as feasibility evidence, not definitive efficacy evidence.

### Stage 4 — Comparative impact study

**Question:** Does the AI-supported approach improve learning compared with a credible alternative?

Where feasible, use a randomised or carefully matched comparison design. For classroom deployment, consider cluster randomisation at class level to reduce contamination, subject to statistical and operational advice.

Possible arms:
- AI-supported targeted practice.
- Comparable non-AI digital practice with equivalent learning time and objectives.
- Existing practice as usual, if it is sufficiently well documented.

The comparison must control, as far as practical, for learning time, teacher attention, content coverage and baseline proficiency.

### Stage 5 — Longitudinal monitoring

**Question:** Do benefits persist, and are there unintended effects?

- Measure retention and transfer.
- Monitor learner autonomy and over-reliance.
- Check whether recommendations narrow learning exposure.
- Review subgroup and accessibility findings.
- Monitor teacher workload and operational cost.

## 7. Study design considerations

Before a study:
1. Define one primary research question and primary outcome.
2. Select or validate assessment instruments.
3. Determine sample size through a power analysis with a qualified evaluator.
4. Predefine inclusion/exclusion rules and analysis.
5. Document consent, assent, school permissions and data governance.
6. Register or otherwise time-stamp the protocol where appropriate.
7. Plan missing-data handling and attrition analysis.
8. Ensure the comparison condition is educationally acceptable.

Avoid selecting outcomes after seeing results. Report null and negative findings as well as positive findings.

## 8. Example research question

**Does targeted AI-supported vocabulary practice improve delayed retention of selected B1 phrasal verbs compared with equivalent non-AI digital practice over the same study period?**

Possible design:
- Participants: learners in an agreed B1 cohort, subject to school and ethics approval.
- Intervention: short practice sessions generated from approved templates, with validated answer keys and formative feedback.
- Comparison: equivalent practice items and time without adaptive AI generation.
- Primary outcome: score on an independently developed delayed retention assessment.
- Secondary outcomes: immediate post-test, transfer task, learner confidence, teacher workload and content defect rate.

This is an illustrative study proposal, not a completed experiment.

## 9. Analysis plan

- Report baseline characteristics and group comparability.
- Estimate between-group differences with confidence intervals.
- Account for clustering by class or school where relevant.
- Report effect sizes, not only p-values.
- Analyse missingness and attrition.
- Predefine subgroup analyses and avoid over-interpreting small samples.
- Separate exploratory analysis from confirmatory outcomes.
- Include qualitative findings to explain mechanisms and unintended consequences.

## 10. Decision framework

| Evidence | Product decision |
|---|---|
| Serious content or safety defects | Stop or restrict the affected workflow |
| Usability problems | Redesign before broader pilot |
| Good usability but no learning signal | Revisit learning design; do not scale on engagement alone |
| Positive short-term gain but no retention | Investigate durability and practice schedule |
| Learning gain with unacceptable subgroup harm | Do not scale until mitigated |
| Positive learning evidence, acceptable quality/fairness and viable operations | Consider controlled expansion |

## 11. Reporting principles

Any public or internal impact claim should state:
- Population and learning context.
- Intervention and comparison.
- Study duration and exposure.
- Assessment instrument and timing.
- Sample size and attrition.
- Effect estimate and uncertainty.
- Limitations and conflicts of interest.
- Whether the result was pre-specified or exploratory.

Avoid claims such as "AI improves learning" without specifying the intervention, learner group, outcome and evidence.

## 12. Open questions

- Which learning objectives are sufficiently narrow for a first evaluation?
- Which validated assessment instruments are available?
- What study design is feasible in partner schools?
- What minimum meaningful learning difference matters to teachers and learners?
- What is the acceptable teacher workload and cost per learner?
- How will accessibility and fairness outcomes be incorporated into scale decisions?

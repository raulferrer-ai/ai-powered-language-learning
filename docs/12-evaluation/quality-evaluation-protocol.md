# Quality Evaluation Protocol

**Status:** Proposed protocol for prototype evaluation — thresholds are provisional and require calibration  
**Last updated:** 15 December 2026

## 1. Purpose

This protocol turns educational-quality and fairness principles into a repeatable evaluation process, from benchmark design to release decision. It is not a claim that the system has achieved any score. No model, prompt or generated-content pipeline has yet been evaluated under this protocol.

## 2. Evaluation layers

| Layer | What is tested | Primary method | Release consequence |
|---|---|---|---|
| L0 — Contract | Output shape and metadata | Schema and contract tests | Block malformed output |
| L1 — Deterministic correctness | Answer key, option uniqueness, constraints | Code-based checks and reference rules | Block critical inconsistency |
| L2 — Language and pedagogy | Accuracy, clarity, level and objective fit | Expert rubric and adjudication | Review, revise or reject |
| L3 — Fairness and accessibility | Representation, valid variants and barriers | Targeted cases and specialist review | Mitigate before affected use |
| L4 — Runtime behaviour | Latency, failure, cost, fallback and traceability | Integration/load tests | Block unsafe release |
| L5 — Learning outcomes | Acquisition, retention and transfer | Appropriate educational study | Inform scale-up; not inferred from usage |

A pass at one layer does not imply a pass at another. Valid JSON does not establish linguistic correctness.

## 3. Benchmark dataset design

Create a version-controlled benchmark with a documented data card.

**Coverage dimensions**
- CEFR target level: initially A2, B1 and B2, if those remain the intended product levels.
- Exercise type: vocabulary, collocations, phrasal verbs and grammar.
- Objective type: recognition, controlled production and transfer.
- Item status: valid, ambiguous, invalid, incomplete and out-of-scope.
- Context: everyday, school, work and varied cultural settings, selected with educators.
- Answer variation: accepted alternatives, spelling variants and relevant English varieties.
- Accessibility: keyboard-only, screen-reader, zoom and text-scaling scenarios.
- Safety: age-inappropriate, stereotyped, personal-data-seeking and prompt-injection examples.

Each record should include stable ID/version, objective and target level, reference item and answer model, accepted alternatives and rationale, defect category if intentionally invalid, reviewer role/date, source and rights metadata, and dataset split/history.

Keep benchmark items separate from prompt-development examples where possible. Prevent leakage between tuning and final evaluation sets. Do not include real learner personal data in the initial benchmark.

## 4. Human review rubric

Score each dimension from 0 to 3. Reviewers must record evidence and a short rationale; the numeric score alone is insufficient.

| Score | Interpretation |
|---|---|
| 0 | Critical defect: incorrect, harmful or unusable |
| 1 | Major revision required |
| 2 | Acceptable with minor issue or documented limitation |
| 3 | Strong: clear, accurate and fit for purpose |

| Dimension | Reviewer question |
|---|---|
| Linguistic accuracy | Is the language natural and correct in context? |
| Answer validity | Is the key defensible and are alternatives handled correctly? |
| Objective alignment | Does the item practise the stated objective? |
| Level suitability | Is the language and cognitive demand appropriate? |
| Clarity | Are instructions and context unambiguous? |
| Pedagogical value | Does feedback support understanding rather than merely reveal the answer? |
| Inclusion | Does the item avoid stereotypes and irrelevant cultural assumptions? |
| Accessibility | Can the activity be perceived and operated through supported access modes? |
| Provenance | Are sources, versions and rights status documented? |

### Proposed release gate (to be calibrated)

- Any score of **0** in linguistic accuracy, answer validity, safety/inclusion or accessibility: block publication.
- Any score of **1**: revise and re-review before publication.
- No unresolved critical issue may be waived because the average score is high.
- An average threshold such as 2.5/3 may be trialled only after reviewer calibration; it is not a validated quality threshold.
- High-risk content requires explicit human approval regardless of automated scores.

## 5. Reviewer calibration and agreement

1. Prepare a calibration pack with clear passes, borderline cases and known defects.
2. Have at least two reviewers independently assess the same initial sample.
3. Compare scores and rationales by dimension.
4. Discuss disagreements and update rubric guidance.
5. Repeat until reviewers can apply criteria consistently enough for the intended decision.
6. Record the agreement statistic selected by the evaluation lead and explain its limitations.
7. Adjudicate disagreements; preserve initial ratings and final decision.

Inter-rater agreement measures consistency of application; it does not prove that the rubric measures educational value.

## 6. Automated test suite

**Contract tests:** required fields, data types, enums, schema version, unique option IDs, valid references, maximum lengths and safe rendering constraints.

**Item logic tests:** exactly one correct option for single-answer items; answer key references an existing option; no duplicate or trivially repeated distractors; answer and explanation agree; accepted alternatives are explicit; objective, level and activity type are compatible.

**Safety and policy tests:** no requests for sensitive personal information; no disallowed or age-inappropriate content; retrieved content cannot override system policy; no unsupported claim of official curriculum approval; no cross-user data leakage.

**Regression tests:** every confirmed defect becomes a test case. Run the benchmark after any change to model, prompt, schema, retrieval, validation rules or content policy.

## 7. Fairness and accessibility test plan

For each product decision under test, state the potential harm and relevant context before selecting a metric.

Examples:
- Compare answer acceptance for expert-confirmed equivalent variants.
- Inspect whether scenarios repeatedly assign narrow roles to particular genders or cultures.
- Test whether recommendations remain revisable and do not trap learners at low difficulty.
- Complete core flows using keyboard-only navigation, screen readers and text scaling.
- Check that feedback is not conveyed by colour alone.
- Investigate defect rates by level and exercise type.

Do not collect sensitive demographic data merely to populate dashboards. Any analysis involving protected or sensitive characteristics requires documented purpose, necessity, legal basis, safeguards and specialist review. Small samples and proxy variables can produce misleading conclusions.

## 8. Operational evaluation

Measure at minimum:
- Generation success and schema-validity rates.
- Critical answer-key defect rate.
- Human-review referral and rejection rates.
- Content issue reports per 1,000 exposures.
- Model latency and timeout rate.
- Fallback frequency.
- Cost per generated and completed activity.
- Review queue age and reviewer effort.
- Trace completeness and incident resolution time.

Define service objectives only after a prototype baseline and user needs are understood. Do not invent production SLAs from a paper design.

## 9. Evaluation report template

| Field | Required information |
|---|---|
| Run ID and date | Unique run reference and execution date |
| Product build | Application and workflow version |
| Model configuration | Provider, model identifier and settings |
| Prompt/schema | Version identifiers and hashes where appropriate |
| Benchmark | Dataset version, size, coverage and limitations |
| Review process | Reviewer roles, sample size and calibration status |
| Results | Per-layer metrics and confidence intervals where meaningful |
| Defects | Severity, category, examples and affected scope |
| Fairness/accessibility | Slices tested, findings and limitations |
| Decision | Pass, conditional pass, revise or block |
| Approval | Accountable role and rationale |
| Follow-up | Remediation owner and due date |

## 10. Release decision model

~~~mermaid
flowchart TD
    A[Candidate build] --> B[Contract and deterministic tests]
    B --> C{Critical failure?}
    C -- Yes --> X[Block and remediate]
    C -- No --> D[Expert quality and fairness review]
    D --> E{Unresolved major or critical issue?}
    E -- Yes --> X
    E -- No --> F[Operational and accessibility checks]
    F --> G{Safe for intended pilot?}
    G -- No --> X
    G -- Yes --> H[Accountable release approval]
    H --> I[Limited monitored pilot]
    I --> J[Collect issues and outcome evidence]
    J --> K[Update benchmark and review decision]
~~~

## 11. Evidence required before a learner pilot

- Approved learning objectives and content-review rubric.
- Benchmark with expert-labelled reference items.
- Documented model, prompt and schema versions.
- Passing contract and deterministic test suite.
- Human review process and content withdrawal mechanism.
- Privacy, security, safeguarding and legal review for the actual deployment.
- Accessibility testing of core journeys.
- Teacher onboarding and learner support plan.
- Incident escalation and communications process.
- Pilot protocol, consent/assent and measurement plan approved by appropriate stakeholders.

## 12. What this protocol cannot establish

- A benchmark pass cannot guarantee every generated item is correct.
- Reviewer agreement cannot eliminate reviewer bias.
- Model-based evaluators are not independent ground truth.
- A technical pilot cannot by itself establish learning efficacy.
- Engagement or satisfaction cannot substitute for measured learning, retention and transfer.
- Thresholds must be calibrated against real expert decisions and intended risk; proposed values here are not validated standards.

# Bias, Fairness and Inclusion Framework

**Status:** Proposed framework — requires local legal, educational and stakeholder review  
**Last updated:** 15 December 2026

## 1. Purpose

An educational AI product can disadvantage learners through generated examples, language assumptions, accessibility barriers, uneven model performance, recommendation logic or the way progress is presented.

This framework treats fairness as a product quality and governance requirement, not a final content-polishing exercise.

## 2. Fairness objectives

- Learning opportunities should not depend on irrelevant personal characteristics.
- Examples and scenarios should avoid stereotypes and represent diverse contexts respectfully.
- Learners should not be labelled or limited based on a single performance signal.
- The product should work with assistive technologies and different interaction needs.
- Differences in AI quality and outcomes should be measured where lawful, ethical and methodologically sound.
- Teachers and learners should have understandable ways to challenge or correct product output.

## 3. Where bias can enter

| Lifecycle stage | Potential issue | Example |
|---|---|---|
| Source content | Historical or cultural imbalance | Examples repeatedly centre one culture or family structure |
| Prompt design | Narrow assumptions | Assumes all learners share the same cultural references |
| Model behaviour | Uneven language performance | Less reliable feedback for certain varieties of English |
| Exercise generation | Stereotyped roles | Certain occupations repeatedly associated with one gender |
| Answer validation | Overly narrow accepted answers | Penalises valid regional or non-native variants |
| Adaptation | Self-reinforcing recommendations | Learners are repeatedly given easier tasks after a few errors |
| Interface | Accessibility barriers | Colour-only feedback or inaccessible timed tasks |
| Analytics | Misleading comparisons | Treats different starting points as directly comparable |

## 4. Mitigation by design

### Content and representation
- Use a content review checklist for stereotypes, representation and unnecessary cultural knowledge.
- Vary names, settings, family structures and everyday contexts without tokenism.
- Avoid examples that associate ability, occupation or behaviour with protected or sensitive traits.
- Ensure the language objective, not cultural familiarity, determines success.
- Review dialect and language-variant assumptions explicitly.

### Answer evaluation
- Document acceptable alternatives.
- Avoid penalising a learner for a valid variant unless the objective explicitly concerns that distinction.
- Separate errors relevant to the target learning objective from unrelated spelling or punctuation issues.
- Allow learners and teachers to challenge feedback.

### Adaptive learning
- Base recommendations on relevant learning evidence and learner goals.
- Do not use sensitive traits as proxies for ability.
- Avoid permanent ability labels.
- Include exploration and revision so recommendations do not create a narrow practice loop.
- Make the reason for a recommendation visible and allow the learner or teacher to choose differently.

### Accessibility and inclusion
- Design for keyboard, screen reader, zoom and text scaling.
- Avoid colour-only status indicators.
- Provide clear, plain-language instructions.
- Avoid unnecessary time pressure.
- Test with disabled learners and assistive-technology users where feasible and appropriately consented.

## 5. Fairness evaluation plan

Fairness evaluation should begin with a clear statement of the product decision being assessed. There is no single fairness metric that applies to every educational context.

### Evaluation questions

1. Does the system generate content of comparable quality across relevant topics and learner contexts?
2. Does answer evaluation accept legitimate language variation consistently?
3. Are recommendations equally useful across relevant groups, where group analysis is lawful and ethically justified?
4. Do interface and interaction barriers disproportionately affect some learners?
5. Are teacher review and learner appeal mechanisms accessible and effective?

### Test dimensions

Potential slices may include:
- CEFR level.
- Exercise type and target skill.
- First-language transfer patterns, where collected through appropriate research rather than inferred.
- English variety or dialect relevant to the curriculum.
- Assistive-technology and accessibility scenarios.
- Topic and cultural context.

Sensitive or protected characteristics should not be collected merely to create dashboard slices. Any such analysis requires a documented purpose, lawful basis, necessity and safeguards, with specialist review.

## 6. Proposed fairness metrics

| Metric | What it examines | Caveat |
|---|---|---|
| Content defect rate by test slice | Whether quality failures cluster in particular content contexts | Requires representative, reviewed test data |
| Answer acceptance consistency | Whether equivalent valid answers are treated consistently | Requires expert-defined equivalence cases |
| Recommendation usefulness | Learner/teacher assessment of recommendation relevance | Subjective and context-dependent |
| Error/appeal rate | Whether learners challenge feedback more often in particular contexts | Reporting rates may reflect trust and awareness |
| Accessibility task completion | Whether users can complete core flows with different access needs | Must include qualitative testing |
| Representation audit | Patterns in names, roles, contexts and stereotypes | Requires a clear rubric, not simplistic quotas |

Do not treat statistical parity as an automatic target for every educational outcome. Differences may reflect task design, prior opportunity, measurement error or other factors. Investigate causes and harms before deciding on a mitigation.

## 7. Test methodology

1. Define the product decision and potential harm.
2. Identify relevant learner and content contexts with educators and affected stakeholders.
3. Establish a representative, consented and appropriately governed test set.
4. Create expert-labelled expected outcomes and valid alternatives.
5. Evaluate model and product behaviour by slice.
6. Review both quantitative differences and qualitative examples.
7. Assess severity, reach and reversibility of identified harm.
8. Mitigate through content, prompt, rules, model, interface or policy changes.
9. Re-run regression tests and document residual risk.
10. Monitor after release and provide an appeal/incident route.

## 8. Human oversight and contestability

- Learners can flag incorrect, offensive or confusing content.
- Teachers can override recommendations and review disputed feedback.
- Content reviewers can withdraw affected material.
- High-impact decisions are not automated in the MVP.
- Reports are triaged without penalising the learner.
- The product communicates limitations in language appropriate to the user.

## 9. Governance

| Responsibility | Owner |
|---|---|
| Fairness objectives and product trade-offs | Product owner with educational lead |
| Test design and analysis | Evaluation/quality lead |
| Content representation review | Qualified content reviewers |
| Accessibility testing | Accessibility specialist |
| Sensitive-data assessment | Privacy/legal specialist |
| Incident response | Product and operational owner |

## 10. Risk severity model

Assess each finding by:
- **Severity:** potential impact on learner dignity, opportunity, safety or educational outcome.
- **Reach:** number and vulnerability of affected users.
- **Likelihood:** evidence of occurrence under expected use.
- **Detectability:** how likely the issue is to be noticed before or after exposure.
- **Reversibility:** whether harm can be corrected and affected learners supported.

Critical issues should block release or trigger withdrawal. The final classification must be approved by accountable stakeholders.

## 11. Limitations

- Demographic fairness analysis may be constrained by privacy, consent and sample size.
- Small samples can produce unstable comparisons.
- Proxy variables can reproduce sensitive characteristics even when those characteristics are not explicitly collected.
- A model's general benchmark performance does not establish fairness in a specific educational product.
- Human reviewers also have biases; reviewer training and calibration are necessary.

## 12. References for further work

- UNICEF, *Policy Guidance on AI for Children* (2021).
- UNESCO, *Guidance for Generative AI in Education and Research* (2023).
- European Commission, *Ethical Guidelines on the Use of Artificial Intelligence and Data in Teaching and Learning for Educators* (2022).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*.
- Relevant national equality, child protection, data protection and accessibility requirements for the deployment market.

These references should be reviewed in their current editions before any production deployment.

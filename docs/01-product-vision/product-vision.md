# Product Vision

**Status:** Initial concept — hypotheses require validation  
**Last updated:** 15 December 2026

## 1. Executive summary

This document proposes an AI-supported English-learning companion for secondary-school learners. The product provides short, curriculum-aware practice activities, adaptive recommendations, guided explanations and formative feedback.

The central proposition is not that AI replaces teachers or conventional learning materials. It is that carefully constrained AI can help learners receive more timely practice and explanations, while teachers retain oversight and the product makes quality and learning outcomes measurable.

The concept is designed around three non-negotiable requirements:

- Learning content must be accurate, appropriate to the learner's level and aligned with explicit learning objectives.
- The experience must not systematically disadvantage learners because of language background, disability, culture, gender or other irrelevant characteristics.
- The product must be evaluated using learning evidence, not engagement metrics alone.

## 2. Problem statement

Learners often need repeated, targeted practice and timely feedback to consolidate vocabulary and grammar. In classroom settings, teacher time is limited and learners progress at different rates. Generic digital exercises may not respond sufficiently to an individual learner's misconceptions, while unrestricted generative AI can produce incorrect, inconsistent or unsuitable explanations and exercises.

The product opportunity is to combine the flexibility of AI generation with the reliability of structured educational design and review.

### Problem hypotheses to validate

| ID | Hypothesis | Discovery method |
|---|---|---|
| H1 | Learners benefit from short practice activities targeted at specific knowledge gaps. | Learner interviews, teacher workshops and baseline assessment |
| H2 | Teachers need visibility and control over AI-generated practice before classroom assignment. | Teacher interviews and workflow observation |
| H3 | Learners value explanations and hints that help them understand errors, not only a score. | Usability testing and learner feedback |
| H4 | A constrained AI workflow can generate useful variety without reducing content quality. | Expert review and controlled content evaluation |
| H5 | Adaptive recommendations can improve practice efficiency without narrowing learner exposure. | Pilot study and fairness analysis |

These are hypotheses, not research findings.

## 3. Product vision

**Help every learner practise the right language skill at the right level, with feedback that builds understanding and gives teachers confidence in the learning process.**

### Product goals

1. Increase access to relevant, level-appropriate practice.
2. Help learners understand mistakes and choose an effective next step.
3. Give teachers oversight of learning objectives, assigned activities and progress.
4. Maintain demonstrable content quality and safe AI behaviour.
5. Establish a credible method for measuring learning outcomes and unintended effects.

### Non-goals

- Replacing teachers, textbooks or the school's learning-management system.
- Making high-stakes placement, grading or progression decisions autonomously.
- Providing unrestricted general-purpose chat to minors.
- Generating factual claims or learning content without validation.
- Claiming learning improvement before a suitable evaluation has been conducted.

## 4. Target users and stakeholders

### Primary learner segment

Working assumption: learners aged approximately 13–18 studying English as a foreign language, with an initial focus on CEFR A2–B2.

This segment is intentionally bounded. Younger learners, adult learners, other languages and CEFR levels require separate discovery and safeguarding decisions.

### User groups

| User | Needs | Product value |
|---|---|---|
| Learner | Relevant practice, understandable feedback, confidence and a clear next step | Personalised practice and guided explanations |
| Teacher | Reliable content, classroom control, visibility and low preparation overhead | Reviewable activities and learner progress summaries |
| Curriculum/content specialist | Alignment, linguistic correctness and consistency | Explicit objectives, level metadata and review workflow |
| School/platform administrator | Privacy, accessibility, security and manageable deployment | Governance controls and auditable operation |
| Product/AI operations team | Quality monitoring, incident handling and cost control | Evaluation datasets, monitoring and release gates |

## 5. Jobs to be done

- **Learner:** "When I make a mistake, help me understand why and practise the underlying skill again."
- **Learner:** "Give me practice that is challenging but achievable, without making me feel labelled by my mistakes."
- **Teacher:** "Help me assign relevant practice while allowing me to inspect and control what students receive."
- **Content specialist:** "Show me how generated content maps to a learning objective and how it was checked."
- **Administrator:** "Give me confidence that student data and AI interactions are handled responsibly."

## 6. Proposed value proposition

| Stakeholder | Value proposition | Evidence required |
|---|---|---|
| Learner | More relevant practice and actionable formative feedback | Learning gain, perceived usefulness and accessibility testing |
| Teacher | Less repetitive preparation and better visibility of misconceptions | Teacher time study, adoption and quality review |
| School | Governed AI-supported practice with clear controls | Privacy/security review, accessibility audit and operational reliability |
| Publisher | A reusable approach to responsible AI-enhanced learning products | Content quality, product adoption, learning impact and sustainable unit economics |

## 7. Product experience

A typical learner journey:

1. The learner enters through a school-approved account or a privacy-preserving demo mode.
2. The learner selects an assigned topic or a teacher-recommended learning objective.
3. The product offers a short diagnostic or uses recent, relevant evidence of mastery.
4. The learner completes a small activity, such as a vocabulary-in-context or phrasal-verb exercise.
5. The product checks the answer against an explicit answer model and accepted alternatives.
6. Feedback explains the relevant rule and offers a hint or a follow-up question.
7. The learner receives a recommended next activity, with a way to revisit the objective.
8. The teacher can inspect assigned work and aggregated progress, subject to role permissions.

## 8. Product scope

### MVP

- English language only.
- CEFR A2–B2 as an initial design range.
- Vocabulary, collocations, phrasal verbs and selected grammar objectives.
- A bounded exercise generator using approved templates.
- Answer checking and formative feedback.
- A guided tutor restricted to the current learning objective and approved knowledge sources.
- Basic learner progress and teacher assignment/review capabilities.
- Content quality, safety and fairness evaluation before release.

### Later opportunities

- Additional languages and CEFR levels.
- More exercise types, including listening and writing.
- Teacher authoring and curriculum mapping tools.
- LMS integration using appropriate standards.
- Longitudinal learning analytics after privacy and validity review.

## 9. Product principles

1. Learning objective first; prompt second.
2. Use the smallest AI capability that solves the user problem.
3. Keep answer keys, scoring rules and learning objectives outside the generative model wherever feasible.
4. Explain feedback in learner-appropriate language.
5. Allow teacher review and override.
6. Do not infer sensitive learner attributes to personalise practice.
7. Offer accessible alternatives and avoid unnecessary time pressure.
8. Monitor differential quality across relevant learner groups.
9. Treat model, prompt, content and curriculum changes as product changes requiring regression evaluation.

## 10. Assumptions and open questions

| Topic | Current assumption | Question to resolve |
|---|---|---|
| Age range | 13–18 | Which school years and local safeguarding requirements apply? |
| Language | English | Which market and curriculum should be first? |
| Level | CEFR A2–B2 | How will initial level be established and reviewed? |
| Teacher role | Teacher can assign and review | What degree of control is operationally realistic? |
| Content sources | Approved editorial/curriculum content | Which rights and content licences permit retrieval and transformation? |
| AI provider | Provider-agnostic LLM layer | Which deployment, data-processing and residency requirements apply? |
| Assessment | Formative only in MVP | Which validated instruments are available for impact evaluation? |

## 11. Success definition

The product should only be considered successful if it demonstrates all of the following:

- Acceptable educational content quality under expert review.
- Safe, predictable behaviour within the defined learning scope.
- No material unresolved fairness or accessibility issue.
- Positive learner and teacher usability evidence.
- Evidence of learning benefit from an appropriately designed evaluation.
- Operational viability, including latency, reliability and cost.

High engagement alone is insufficient.

## 12. Decision gates

- **Discovery gate:** confirm the target learner, teacher workflow and priority learning problem.
- **Content gate:** agree learning objectives, level descriptors, answer models and review standards.
- **AI gate:** demonstrate reliable generation and feedback within a bounded task.
- **Pilot gate:** pass privacy, safeguarding, accessibility, quality and fairness reviews.
- **Scale gate:** demonstrate acceptable learning evidence and operational performance.

## 13. References and standards to consult

The following are starting points for further research, not endorsements or evidence that the proposed product complies:

- Council of Europe, *Common European Framework of Reference for Languages (CEFR)*.
- UNESCO, *Guidance for Generative AI in Education and Research* (2023).
- UNICEF, *Policy Guidance on AI for Children* (2021).
- European Commission, *Ethical Guidelines on the Use of Artificial Intelligence (AI) and Data in Teaching and Learning for Educators* (2022).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*.
- OECD, work on digital education and evaluation of educational interventions.

Applicable legal and regulatory requirements must be assessed for the deployment jurisdiction and the product's actual data and risk profile.

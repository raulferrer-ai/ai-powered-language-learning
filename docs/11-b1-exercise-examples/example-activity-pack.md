# B1 Example Activity Pack

**Status:** Illustrative design examples — not yet reviewed by an English-language specialist or tested with learners  
**Last updated:** 15 December 2026

## 1. Purpose

This pack makes the product concept tangible. It shows how an objective, exercise specification, answer model, feedback and validation rules fit together. These are draft artefacts, not validated teaching materials. A qualified English-language editor must review naturalness, level suitability, accepted variants and distractor validity before classroom use.

## 2. Activity A — B1 phrasal verbs in context

| Field | Value |
|---|---|
| Objective ID | EN-B1-PHRASAL-01 |
| Target level | CEFR B1 (working classification) |
| Focus | Understand common phrasal verbs in everyday contexts |
| Activity type | Multiple choice, one best answer |
| Evidence | Select and explain a phrasal verb in a new context |

**Choose the phrasal verb that best completes the sentence.**

> We had to ______ the meeting until Friday because two people were ill.

A. put off  
B. put on  
C. put up  
D. put out

**Intended answer:** A — put off.

**Formative feedback:** “Put off” means to postpone something. “Until Friday” indicates that the meeting will happen later than planned.

**Validation notes**
- Confirm that the context supports the intended meaning.
- Confirm that only one option is defensible in this sentence.
- Check that distractors are plausible for B1 learners but not valid alternatives here.
- Check that the explanation is accurate.
- Test the item without relying on option-position patterns.

**Follow-up transfer item**

> Maya was ill, so her colleague agreed to ______ her dog for the afternoon.

A. look after  
B. look up  
C. look into  
D. look out

**Intended answer:** A — look after (take care of).

## 3. Activity B — B1 collocations

| Field | Value |
|---|---|
| Objective ID | EN-B1-COLLOC-01 |
| Target level | CEFR B1 (working classification) |
| Focus | Recognise common verb–noun collocations |
| Activity type | Multiple choice, one best answer |
| Evidence | Use a target collocation in a new sentence |

**Choose the word that completes the common expression.**

> If you practise a little every day, you can ______ progress.

A. do  
B. make  
C. take  
D. create

**Intended answer:** B — make progress.

**Formative feedback:** The usual collocation is “make progress”. Collocations are combinations of words that commonly occur together.

**Follow-up production task:** Write one sentence about something you are learning. Use the expression “make progress”.

**Feedback approach:** Provide a model answer and a short rubric. Do not mark an open response solely through an unqualified model judgement. Distinguish target-collocation use from unrelated spelling or punctuation errors.

## 4. Activity C — B1 vocabulary in context

| Field | Value |
|---|---|
| Objective ID | EN-B1-VOCAB-01 |
| Target level | CEFR B1 (working classification) |
| Focus | Infer a familiar word from contextual clues |
| Activity type | Contextual gap-fill |
| Evidence | Select and use a word in a new context |

**Choose the word that best completes the sentence.**

> The train was cancelled, so we had to find an ______ way to get to the city.

A. alternative  
B. ordinary  
C. crowded  
D. familiar

**Intended answer:** A — alternative.

**Formative feedback:** An “alternative” is another possibility that can be used instead of the original one. The cancelled train means the travellers need a different way to reach the city.

**Validation notes:** Check contextual clarity, grammatical fit (“an alternative way”), distractor validity, and vocabulary/sentence complexity for the intended B1 cohort.

## 5. Example structured activity contract

The following JSON is illustrative. A production schema must define strict enums, length limits, localisation rules and versioning.

~~~json
{
  "activity_id": "candidate-b1-phrasal-001",
  "objective_id": "EN-B1-PHRASAL-01",
  "objective_version": "1.0",
  "target_language": "en",
  "target_level": "B1",
  "activity_type": "single_best_answer",
  "instruction": "Choose the phrasal verb that best completes the sentence.",
  "stem": "We had to ___ the meeting until Friday because two people were ill.",
  "options": [
    {"id": "A", "text": "put off"},
    {"id": "B", "text": "put on"},
    {"id": "C", "text": "put up"},
    {"id": "D", "text": "put out"}
  ],
  "answer_key": {
    "accepted_option_ids": ["A"],
    "rationale": "Put off means to postpone something."
  },
  "feedback": {
    "correct": "Correct. Put off means to postpone.",
    "incorrect": "Look at the phrase 'until Friday'. Which option means to postpone?"
  },
  "provenance": {
    "status": "illustrative_candidate",
    "prompt_version": "draft-1",
    "source_references": []
  }
}
~~~

The example intentionally has no approved-source reference. It must not be labelled curriculum-derived or editorially approved.

## 6. Minimum validation contract

1. **Schema:** required fields, types, option IDs and length constraints are valid.
2. **Answer integrity:** answer key matches the item and objective.
3. **Single-answer check:** exactly one best answer exists, or accepted alternatives are explicitly modelled.
4. **Linguistic review:** sentence and explanation are natural, grammatical and accurate.
5. **Level review:** vocabulary, syntax, instructions and cognitive demand fit the intended cohort.
6. **Pedagogical review:** feedback helps the learner understand the target concept.
7. **Fairness and inclusion:** no unnecessary cultural knowledge, stereotypes or irrelevant barriers.
8. **Accessibility:** activity is perceivable and operable without relying on colour, audio alone or time pressure.
9. **Provenance:** objective, source, prompt, model and reviewer versions are recorded.
10. **Release decision:** approval follows the risk tier; model self-evaluation is not sufficient.

## 7. How to use these examples in a pilot

- Ask an English-language specialist to review every item and record corrections.
- Ask teachers whether the objective and feedback fit their teaching sequence.
- Conduct cognitive interviews with a small, appropriately consented learner sample.
- Check whether distractors reveal misconceptions or merely confuse learners.
- Create parallel items for pre/post and delayed assessment; do not reuse the exact practice question as the sole learning measure.
- Add every confirmed defect and accepted alternative to the regression benchmark.

## 8. Limitations

These examples demonstrate a proposed product workflow, not educational efficacy. The CEFR labels are working classifications and require expert confirmation. No learner testing, reliability estimate or learning gain is claimed.

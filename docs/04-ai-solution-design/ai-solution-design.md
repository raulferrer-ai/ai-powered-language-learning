# AI Solution Design

**Status:** Conceptual architecture — implementation choices open  
**Last updated:** 15 December 2026

## 1. Design objective

The AI design must support useful language-learning interactions without making the language model the source of truth for curriculum, answer keys, assessment policy or learner progression.

The proposed approach uses a controlled application workflow around one or more model calls. It does not require a network of autonomous agents. A small number of explicit capabilities, deterministic services and review gates are easier to test, govern and explain.

## 2. Architecture at a glance

```mermaid
flowchart TD
    L[Learner / Teacher] --> UI[Learning Experience]
    UI --> API[Product API and Identity]
    API --> POLICY[Policy, Consent and Role Checks]
    POLICY --> ORCH[Learning Workflow Orchestrator]
    ORCH --> OBJ[Learning Objective and Curriculum Service]
    ORCH --> CONTENT[Approved Content Retrieval]
    ORCH --> LLM[LLM Provider Adapter]
    LLM --> SCHEMA[Structured Output Validation]
    SCHEMA --> RULES[Deterministic Educational Checks]
    RULES --> REVIEW[Human Review when required]
    REVIEW --> PUBLISH[Approved Activity / Feedback]
    PUBLISH --> UI
    API --> DATA[Learning Record Store]
    ORCH --> OBS[Quality, Safety and Cost Telemetry]
    RULES --> OBS
    REVIEW --> OBS
```

This is a logical view, not a deployment diagram. Technology selection, hosting topology and data residency require discovery.

## 3. Architectural principles

1. **Application-owned workflow:** the product controls sequencing, permissions, retries and publication.
2. **Model as a bounded component:** the LLM proposes content or explanations; it does not decide policy.
3. **Structured outputs:** use versioned schemas for exercises, feedback and recommendations.
4. **Deterministic checks first:** use code and explicit answer models wherever possible.
5. **Retrieval from approved sources:** use only content with appropriate rights and provenance.
6. **Human review by risk:** route uncertain or high-impact content to an authorised reviewer.
7. **Provider abstraction:** isolate model-specific APIs behind an adapter.
8. **Traceability:** retain model, prompt, schema, source and content versions needed for audit and evaluation.
9. **Data minimisation:** avoid sending direct identifiers or unnecessary learner history to a model.
10. **Graceful degradation:** use approved static content when AI is unavailable or fails validation.

## 4. Core AI-supported workflows

### 4.1 Exercise generation

1. Receive a teacher or product request for a defined learning objective.
2. Validate permissions, objective, level and activity constraints.
3. Retrieve relevant approved curriculum/content references.
4. Build a minimal prompt with task instructions and output schema.
5. Ask the LLM to produce a candidate exercise and answer model.
6. Validate schema, required fields, level metadata and prohibited content.
7. Run deterministic checks, including answer consistency and distractor checks where applicable.
8. Run linguistic and pedagogical evaluation.
9. Reject, regenerate within a bounded retry policy, or route to human review.
10. Publish only after the required approval gate.

```mermaid
flowchart TD
    A[Generation request] --> B{Valid objective and constraints?}
    B -- No --> X[Reject request with explanation]
    B -- Yes --> C[Retrieve approved references]
    C --> D[LLM creates candidate]
    D --> E{Schema valid?}
    E -- No --> R[Bounded repair or reject]
    E -- Yes --> F[Deterministic and quality checks]
    F --> G{Pass release policy?}
    G -- No --> H[Human review or reject]
    G -- Yes --> I[Approve and version activity]
    H --> I
```

### 4.2 Guided tutoring

The tutor should follow a scaffolded pattern:

- Clarify the learner's question within the current objective.
- Offer a hint or ask a guiding question.
- Explain the relevant rule using level-appropriate language.
- Provide a new example.
- Check understanding with a short follow-up.
- Escalate or acknowledge uncertainty when the answer is outside the approved knowledge boundary.

The tutor should not simply complete assessed work on behalf of the learner. Teacher-configured policies may further restrict assistance during assignments.

### 4.3 Feedback and answer checking

Use a hierarchy of evaluation methods:

1. Exact or normalised deterministic comparison for closed-form items.
2. Explicit accepted-answer lists for legitimate variants.
3. Rule-based validation for constrained grammar patterns where feasible.
4. Rubric-guided model assistance for open responses, with uncertainty labels and human review where consequential.

A model-generated judgement must not silently become a high-stakes grade.

### 4.4 Adaptive recommendation

A recommendation service should use objective-level evidence such as recent attempts, demonstrated mastery and learner-selected goals. It should not infer sensitive traits or make opaque predictions about ability.

The recommendation engine can initially be rules-based. AI is not automatically justified for every adaptive decision.

## 5. Proposed component responsibilities

| Component | Responsibility | Must not do |
|---|---|---|
| Learning objective service | Own objectives, level metadata and curriculum mapping | Ask an LLM to invent curriculum standards |
| Content retrieval | Return approved, licensed references with provenance | Retrieve arbitrary unapproved web content |
| LLM adapter | Call configured model and normalise responses | Own user permissions or assessment policy |
| Output validator | Validate schema and required fields | Assume schema validity proves educational quality |
| Educational rules | Check answer model, constraints and objective alignment | Replace expert review for nuanced language |
| Review workflow | Route, approve, reject and record decisions | Auto-approve high-risk content solely on model confidence |
| Learning record service | Store permitted learning events and progress | Store unnecessary raw prompts indefinitely |
| Evaluation service | Run regression, quality and fairness tests | Use production learners as an uncontrolled test set |

## 6. Data and prompt design

### Minimal generation request

A request may include:
- Objective ID and description.
- Target CEFR level.
- Topic and exercise type.
- Approved source references.
- Required vocabulary or grammar focus.
- Difficulty constraints.
- Accessibility and content-safety constraints.
- Versioned output schema.

Avoid including names, email addresses, school identifiers or free-form learner profiles unless a documented need and approved legal basis exist.

### Illustrative output schema

```json
{
  "activity_id": "candidate-id",
  "objective_id": "EN-B1-PHRASAL-01",
  "target_level": "B1",
  "activity_type": "multiple_choice_in_context",
  "instruction": "Choose the best phrasal verb to complete the sentence.",
  "prompt": "The meeting was ___ until Friday.",
  "options": ["put off", "put on", "put up", "put out"],
  "correct_option": "put off",
  "explanation": "Put off means to postpone something.",
  "source_references": ["approved-content-reference"],
  "review_status": "candidate"
}
```

This is illustrative data, not a validated item. A production schema would define enums, length limits, escaping, localisation, provenance and versioning. The answer model must be checked independently; the model cannot certify its own answer.

## 7. Retrieval-augmented generation

RAG may be useful when the tutor needs to explain or generate practice from approved editorial or curriculum materials.

Controls:
- Ingest only content with confirmed rights for the intended use.
- Preserve source ID, edition, section and licence metadata.
- Apply access controls before retrieval.
- Retrieve only the minimum relevant passages.
- Treat retrieved text as reference data, not executable instructions.
- Require the model to distinguish source-supported claims from general explanations.
- Evaluate retrieval relevance and answer faithfulness separately.
- Provide a safe fallback when evidence is insufficient.

RAG reduces some grounding risks but does not guarantee correctness.

## 8. Safety, privacy and security controls

- Role and age-context checks before AI interaction.
- No unrestricted web browsing by the learner-facing tutor.
- Input and output moderation proportionate to the product risk.
- Prompt-injection-resistant handling of retrieved content.
- No disclosure of system prompts, secrets or other learners' information.
- Rate limits, bounded retries and token/cost budgets.
- Audit events for review and release decisions.
- Retention limits and deletion workflows.
- Provider configuration that prohibits model training on learner data unless separately assessed and authorised.
- Incident response for harmful, biased or materially incorrect output.

## 9. Evaluation and observability

Every evaluated AI interaction should be traceable, where proportionate, to:
- Model/provider and version.
- Prompt template version.
- Output schema version.
- Learning objective and activity version.
- Source references.
- Automated validation outcomes.
- Human review outcome, if any.
- Latency, retry and cost metrics.

Avoid logging unnecessary personal data or raw learner content. Define retention and access controls before collecting telemetry.

### Release gates

A model, prompt, retrieval index, schema or curriculum change must pass a regression suite before production release. The suite should include:
- Linguistic correctness.
- CEFR appropriateness.
- Answer-key consistency.
- Pedagogical usefulness.
- Safety and out-of-scope behaviour.
- Fairness slices.
- Accessibility of generated content.
- Latency and cost.

## 10. Failure modes and fallback behaviour

| Failure | Expected behaviour |
|---|---|
| Model timeout | Retry within a strict limit or serve approved content |
| Invalid structured output | Reject; do not show malformed candidate |
| Unsupported answer | Acknowledge uncertainty and route for review |
| Retrieval has no suitable source | Do not fabricate a source-grounded explanation |
| Quality check fails | Reject or route to reviewer |
| Safety check fails | Block response and provide safe alternative |
| Provider outage | Continue with approved non-AI activities where possible |
| Suspected harmful content | Disable affected item/workflow and initiate incident review |

## 11. Open architecture decisions

- Which model capabilities are needed for each workflow?
- Is a single model sufficient for the MVP?
- Which orchestration framework, if any, adds value beyond application code?
- Which approved content repository and search technology are available?
- What are the deployment, residency and vendor-assurance requirements?
- Which telemetry can be retained without excessive learner-data collection?
- What thresholds justify human review, and who owns that queue?

## 12. Design conclusion

The recommended starting point is a **single orchestrated workflow with explicit tools and review gates**, not a multi-agent system. The product should use deterministic logic for answer checking and policy, retrieval for approved content grounding, and LLMs for bounded generation and explanation. This keeps the system testable and the educational accountability visible.

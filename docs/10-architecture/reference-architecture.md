# Reference Architecture and Interaction Flows

**Status:** Proposed logical architecture — deployment and technology choices require discovery  
**Last updated:** 15 December 2026

## 1. Architecture decision

Use an application-orchestrated workflow with bounded AI capabilities, deterministic services and explicit human approval. Do not begin with a multi-agent system. The application owns sequencing, permissions, retries, release gates and auditability. A model may propose an exercise, hint or explanation; it cannot approve its own work, change curriculum policy or independently determine consequential learner outcomes.

## 2. System context

~~~mermaid
flowchart LR
    Learner[Learner] --> Experience[Web / mobile experience]
    Teacher[Teacher / editor] --> Console[Teacher and editorial console]
    Experience --> API[Product API]
    Console --> API
    API --> Policy[Identity, roles and consent]
    Policy --> Workflow[Learning workflow]
    Workflow --> Objectives[Objective and level catalogue]
    Workflow --> Library[Approved content library]
    Workflow --> Model[Model provider adapter]
    Workflow --> Validation[Validation services]
    Validation --> Review[Human review queue]
    Review --> Library
    API --> Records[Learning records]
    Workflow --> Telemetry[Quality and operational telemetry]
    Validation --> Telemetry
~~~

This is a logical system context, not a cloud deployment specification. Hosting, database, identity provider and model provider remain open decisions.

## 3. Component responsibilities

| Component | Responsibility | Must not do |
|---|---|---|
| Learning experience | Accessible learner and teacher workflows | Contain provider credentials or business policy |
| Product API | Stable application boundary and request validation | Expose raw model-provider endpoints |
| Identity and policy | Role, consent, age-context and permission checks | Delegate authorisation to the LLM |
| Objective catalogue | Own versioned objectives and level metadata | Ask the LLM to invent curriculum standards |
| Approved content library | Return licensed, versioned source references | Treat arbitrary web content as approved |
| Workflow orchestrator | Sequence steps, retries and release gates | Make opaque autonomous decisions |
| Model adapter | Isolate provider-specific APIs and normalise output | Own user permissions or assessment policy |
| Validation services | Check schema, answer integrity and quality criteria | Assume valid JSON means educationally valid |
| Review service | Record approve, revise and reject decisions | Auto-approve high-risk content from model confidence |
| Learning record service | Store permitted learning events and progress | Retain unnecessary raw prompts indefinitely |
| Telemetry | Measure quality, safety, reliability and cost | Become a store for unnecessary personal data |

## 4. Exercise-generation sequence

~~~mermaid
sequenceDiagram
    actor T as Teacher / Product
    participant API as Product API
    participant P as Policy service
    participant O as Workflow orchestrator
    participant C as Objective and content services
    participant M as Model adapter
    participant V as Validators
    participant H as Human reviewer
    participant L as Approved library

    T->>API: Request activity for objective and level
    API->>P: Check role, purpose and policy
    P-->>API: Authorised request context
    API->>O: Start generation with trace ID
    O->>C: Resolve objective and approved references
    C-->>O: Versioned constraints and source IDs
    O->>M: Minimal prompt and output schema
    M-->>O: Candidate activity
    O->>V: Validate schema, answer and quality
    V-->>O: Findings and risk flags
    alt Release gates pass for this risk tier
        O->>L: Store approved version and provenance
        L-->>O: Published activity ID
    else Review or correction required
        O->>H: Submit candidate and validation evidence
        H-->>O: Approve, revise or reject
        opt Approved after review
            O->>L: Store approved version and reviewer decision
        end
    end
~~~

## 5. Runtime boundaries

The learner-facing API should expose product concepts, not raw model-provider endpoints. Example commands are requestPractice(objectiveId, level, activityType), submitResponse(activityId, response), requestHint(activityId, attemptContext) and reportContentIssue(activityId, category, explanation).

The API validates identity, role, consent context, request limits and activity state before starting AI work.

The model adapter receives only the information required for the task: objective and target level, exercise type and output schema, relevant approved source excerpts or IDs, and explicit constraints. Do not send direct identifiers, school names, contact details or a full learner profile by default. Personalisation should use the minimum necessary learning signals.

Keep separate records for approved content and versions, candidate generations and validation findings, reviewer decisions, learner attempts and progress events, and operational traces. Apply distinct access and retention policies.

## 6. Generated-content state model

~~~mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Candidate: Model response
    Candidate --> Rejected: Schema or policy failure
    Candidate --> Validating: Schema valid
    Validating --> Approved: Release gates passed
    Validating --> NeedsReview: Uncertainty or risk
    Validating --> Rejected: Critical defect
    NeedsReview --> Approved: Reviewer approves
    NeedsReview --> RevisionRequired: Reviewer requests changes
    NeedsReview --> Rejected: Reviewer rejects
    RevisionRequired --> Candidate: New version
    Approved --> Withdrawn: Defect or incident
    Approved --> [*]
~~~

Every transition records actor or service, timestamp, content version, reason and trace ID. A revised candidate is a new version; never silently overwrite an approved activity already used by learners.

## 7. Failure handling and fallback

| Failure | Expected behaviour |
|---|---|
| Model timeout or provider outage | Retry within a strict limit; otherwise offer approved static practice |
| Invalid structured output | Reject or perform one bounded repair; never publish malformed content |
| Answer-key inconsistency | Block publication and create a quality finding |
| Low confidence or evaluator disagreement | Route to human review or reject |
| No approved source available | Do not imply curriculum alignment |
| Telemetry unavailable | Preserve safe core learning; queue minimal events where feasible |
| Learner reports harmful content | Disable the item when severity warrants and investigate related versions |

## 8. Security, privacy and governance

- Enforce server-side authorisation on every operation.
- Separate learner, teacher, reviewer and administrator permissions.
- Use encryption in transit and at rest, managed secrets and environment-specific configuration.
- Define retention and deletion for account, learning, review and telemetry data separately.
- Use age-appropriate notices and required permissions/consents for the actual deployment context.
- Conduct privacy, security, child-safeguarding and regulatory assessments before a real pilot.
- Treat retrieved documents and learner inputs as untrusted data.
- Maintain incident response, content withdrawal and audit procedures.

## 9. Architecture decisions and open questions

| Decision | Current proposal | Evidence needed |
|---|---|---|
| Orchestration | One application-owned workflow | Prototype complexity and operational needs |
| Agent topology | No autonomous multi-agent network in MVP | Demonstrated need not met by explicit services |
| Model provider | Provider adapter; vendor not selected | Quality, privacy, latency, cost and residency |
| Content grounding | Approved retrieval where needed | Rights, metadata and retrieval evaluation |
| Adaptive logic | Start rules-based and explainable | Evidence a more complex model improves outcomes |
| Storage | Separate content, learning and audit concerns | Data model, retention, scale and hosting |
| Human review | Risk-based review with accountable roles | Editorial capacity and acceptable release risk |

## 10. MVP deployment view

A first pilot could use a responsive web client, backend API and workflow worker, relational database, object storage where needed, model-provider adapter, background job queue and centralised logs/metrics. This is a logical starting point, not a selected vendor stack. Deployment must follow privacy, security, procurement, data-residency and cost review.

## 11. Architecture acceptance criteria

1. Each AI use case has a defined input/output contract and owner.
2. Identity and policy checks happen before model invocation.
3. Candidate content cannot be published without the relevant release gates.
4. Published activities retain objective, source, prompt, model and schema provenance as applicable.
5. Human review decisions are auditable.
6. Learner records are minimised and separated from unnecessary prompt content.
7. Model failure has a safe fallback.
8. Quality, fairness, cost and reliability events can be measured.
9. A reviewer can withdraw an activity and identify related versions.
10. The prototype can be tested without real minors' personal data.

"""Domain contracts for the language-learning prototype."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class LearningObjective(StrictModel):
    id: str
    title: str
    description: str
    target_level: Literal["B1"]


OBJECTIVES: dict[str, LearningObjective] = {
    "EN-B1-PHRASAL-01": LearningObjective(
        id="EN-B1-PHRASAL-01",
        title="Common phrasal verbs in context",
        description="Understand and use common phrasal verbs in everyday situations.",
        target_level="B1",
    )
}


class Option(StrictModel):
    id: str = Field(min_length=1, max_length=2)
    text: str = Field(min_length=1, max_length=80)


class AnswerKey(StrictModel):
    accepted_option_ids: list[str] = Field(min_length=1, max_length=4)
    rationale: str = Field(min_length=1, max_length=500)


class Feedback(StrictModel):
    correct: str = Field(min_length=1, max_length=500)
    incorrect: str = Field(min_length=1, max_length=500)


class ActivityCandidate(StrictModel):
    objective_id: str
    target_level: Literal["B1"]
    activity_type: Literal["single_best_answer"]
    instruction: str = Field(min_length=1, max_length=240)
    stem: str = Field(min_length=1, max_length=500)
    options: list[Option] = Field(min_length=2, max_length=6)
    answer_key: AnswerKey
    feedback: Feedback


class ActivityRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str
    candidate: ActivityCandidate
    provider: str
    validation_status: Literal["passed", "blocked"]
    validation_findings: list[str]
    review_status: Literal["pending", "approved", "rejected"] = "pending"
    reviewer_note: str | None = None
    attempts: list[dict] = Field(default_factory=list)


class GenerateRequest(StrictModel):
    objective_id: str = "EN-B1-PHRASAL-01"


class ReviewRequest(StrictModel):
    decision: Literal["approve", "reject"]
    note: str = Field(min_length=3, max_length=500)


class AnswerRequest(StrictModel):
    option_id: str = Field(min_length=1, max_length=2)

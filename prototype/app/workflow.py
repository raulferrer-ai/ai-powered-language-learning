"""Application workflow: generate, validate, review, deliver and record."""
from uuid import uuid4

from pydantic import ValidationError

from .domain import (
    OBJECTIVES,
    ActivityCandidate,
    ActivityRecord,
    AnswerRequest,
    ReviewRequest,
)
from .providers import ExerciseProvider


class WorkflowError(Exception):
    def __init__(self, message: str, status_code: int = 400) -> None:
        super().__init__(message)
        self.status_code = status_code


class LearningWorkflow:
    def __init__(self, provider: ExerciseProvider) -> None:
        self.provider = provider
        self.activities: dict[str, ActivityRecord] = {}

    def generate(self, objective_id: str) -> ActivityRecord:
        if objective_id not in OBJECTIVES:
            raise WorkflowError("Unknown learning objective.", 404)

        raw_candidate = self.provider.generate(objective_id)
        try:
            candidate = ActivityCandidate.model_validate(raw_candidate)
        except ValidationError as exc:
            record = ActivityRecord(
                id=str(uuid4()),
                candidate=self._safe_candidate_for_blocked_record(),
                provider=self.provider.name,
                validation_status="blocked",
                validation_findings=[f"Schema validation failed: {exc.error_count()} issue(s)."],
                review_status="rejected",
            )
            self.activities[record.id] = record
            return record

        findings = self._validate_candidate(candidate, objective_id)
        record = ActivityRecord(
            id=str(uuid4()),
            candidate=candidate,
            provider=self.provider.name,
            validation_status="passed" if not findings else "blocked",
            validation_findings=findings,
            review_status="pending" if not findings else "rejected",
        )
        self.activities[record.id] = record
        return record

    @staticmethod
    def _safe_candidate_for_blocked_record() -> ActivityCandidate:
        return ActivityCandidate(
            objective_id="EN-B1-PHRASAL-01",
            target_level="B1",
            activity_type="single_best_answer",
            instruction="Candidate blocked because its structure was invalid.",
            stem="This candidate cannot be delivered to a learner.",
            options=[
                {"id": "A", "text": "Unavailable"},
                {"id": "B", "text": "Unavailable"},
            ],
            answer_key={"accepted_option_ids": ["A"], "rationale": "Not applicable."},
            feedback={"correct": "Not available.", "incorrect": "Not available."},
        )

    @staticmethod
    def _validate_candidate(candidate: ActivityCandidate, objective_id: str) -> list[str]:
        findings: list[str] = []
        if candidate.objective_id != objective_id:
            findings.append("Candidate objective does not match the requested objective.")
        option_ids = [option.id for option in candidate.options]
        if len(option_ids) != len(set(option_ids)):
            findings.append("Option identifiers must be unique.")
        if len(candidate.answer_key.accepted_option_ids) != 1:
            findings.append("A single-best-answer activity must have exactly one accepted answer.")
        if not set(candidate.answer_key.accepted_option_ids).issubset(set(option_ids)):
            findings.append("Answer key references an option that does not exist.")
        if len({option.text.strip().casefold() for option in candidate.options}) != len(candidate.options):
            findings.append("Options must not contain duplicate text.")
        return findings

    def review(self, activity_id: str, request: ReviewRequest) -> ActivityRecord:
        record = self._get(activity_id)
        if record.validation_status != "passed":
            raise WorkflowError("A candidate with failed validation cannot be approved.")
        if record.review_status != "pending":
            raise WorkflowError("This candidate has already been reviewed.")
        record.review_status = "approved" if request.decision == "approve" else "rejected"
        record.reviewer_note = request.note
        return record

    def answer(self, activity_id: str, request: AnswerRequest) -> dict:
        record = self._get(activity_id)
        if record.review_status != "approved":
            raise WorkflowError("Only human-approved activities can be delivered to learners.")
        option_ids = {option.id for option in record.candidate.options}
        if request.option_id not in option_ids:
            raise WorkflowError("The selected option does not exist.")
        correct = request.option_id in record.candidate.answer_key.accepted_option_ids
        feedback = record.candidate.feedback.correct if correct else record.candidate.feedback.incorrect
        record.attempts.append({
            "option_id": request.option_id,
            "is_correct": correct,
            "feedback": feedback,
        })
        return {
            "activity_id": record.id,
            "is_correct": correct,
            "feedback": feedback,
            "attempt_number": len(record.attempts),
        }

    def get(self, activity_id: str) -> ActivityRecord:
        return self._get(activity_id)

    def _get(self, activity_id: str) -> ActivityRecord:
        record = self.activities.get(activity_id)
        if record is None:
            raise WorkflowError("Activity not found.", 404)
        return record

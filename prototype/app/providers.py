"""Infrastructure adapters for candidate exercise generation."""
import json
import os
from typing import Protocol
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .domain import OBJECTIVES


class GenerationError(RuntimeError):
    """Raised when a configured generation provider cannot return a candidate."""


class ExerciseProvider(Protocol):
    name: str

    def generate(self, objective_id: str) -> dict:
        """Return an untrusted candidate payload."""


class DemoProvider:
    """Deterministic local provider; no network or API key is required."""

    name = "demo-fixture"

    def generate(self, objective_id: str) -> dict:
        objective = OBJECTIVES[objective_id]
        return {
            "objective_id": objective.id,
            "target_level": objective.target_level,
            "activity_type": "single_best_answer",
            "instruction": "Choose the phrasal verb that best completes the sentence.",
            "stem": "We had to ______ the meeting until Friday because two people were ill.",
            "options": [
                {"id": "A", "text": "put off"},
                {"id": "B", "text": "put on"},
                {"id": "C", "text": "put up"},
                {"id": "D", "text": "put out"},
            ],
            "answer_key": {
                "accepted_option_ids": ["A"],
                "rationale": "Put off means to postpone something.",
            },
            "feedback": {
                "correct": "Correct. Put off means to postpone something.",
                "incorrect": "Look at 'until Friday'. Which option means to postpone?",
            },
        }


class OpenAICompatibleProvider:
    """Small adapter for the OpenAI Chat Completions JSON response format."""

    name = "openai-compatible"

    def __init__(self, api_key: str, model: str, base_url: str) -> None:
        self.api_key = api_key
        self.model = model
        self.base_url = base_url

    def generate(self, objective_id: str) -> dict:
        objective = OBJECTIVES[objective_id]
        system_prompt = (
            "You are an English language exercise author. Return only a JSON object "
            "matching the requested structure. Create one B1 single-best-answer "
            "phrasal-verb item. The answer must be linguistically correct, context "
            "must make one answer clearly best, distractors must be plausible, and "
            "feedback must explain the target meaning. Do not include personal data."
        )
        user_prompt = {
            "objective": objective.model_dump(),
            "required_fields": {
                "objective_id": "string",
                "target_level": "B1",
                "activity_type": "single_best_answer",
                "instruction": "string",
                "stem": "string",
                "options": [{"id": "A", "text": "string"}],
                "answer_key": {"accepted_option_ids": ["A"], "rationale": "string"},
                "feedback": {"correct": "string", "incorrect": "string"},
            },
            "constraints": [
                "Provide four options with IDs A, B, C and D.",
                "Provide exactly one accepted answer.",
                "Use natural English suitable for B1 learners.",
                "Do not claim official curriculum approval.",
            ],
        }
        payload = {
            "model": self.model,
            "temperature": 0.2,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(user_prompt)},
            ],
        }
        request = Request(
            self.base_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urlopen(request, timeout=30) as response:
                response_payload = json.loads(response.read().decode("utf-8"))
            content = response_payload["choices"][0]["message"]["content"]
            result = json.loads(content)
            if not isinstance(result, dict):
                raise ValueError("The model response is not a JSON object.")
            return result
        except (HTTPError, URLError, TimeoutError, KeyError, IndexError, ValueError) as exc:
            raise GenerationError(
                "The configured AI provider failed to return a valid candidate. "
                "No activity was published; try the demo provider or retry later."
            ) from exc


def configured_provider() -> ExerciseProvider:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return DemoProvider()
    return OpenAICompatibleProvider(
        api_key=api_key,
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        base_url=os.getenv(
            "OPENAI_BASE_URL",
            "https://api.openai.com/v1/chat/completions",
        ),
    )

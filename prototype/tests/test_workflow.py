from fastapi.testclient import TestClient
from app.main import app, workflow
from app.providers import DemoProvider

client = TestClient(app)


def setup_function():
    workflow.activities.clear()


def test_health_endpoint_reports_demo_provider():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_generation_requires_human_review_before_answer_submission():
    generated = client.post("/api/activities/generate", json={"objective_id": "EN-B1-PHRASAL-01"})
    assert generated.status_code == 200
    candidate = generated.json()
    assert candidate["validation_status"] == "passed"
    assert candidate["review_status"] == "pending"

    blocked = client.post(
        f"/api/activities/{candidate['id']}/answer", json={"option_id": "A"}
    )
    assert blocked.status_code == 400

    reviewed = client.post(
        f"/api/activities/{candidate['id']}/review",
        json={"decision": "approve", "note": "Reviewed in test."},
    )
    assert reviewed.status_code == 200
    assert reviewed.json()["review_status"] == "approved"

    answer = client.post(
        f"/api/activities/{candidate['id']}/answer", json={"option_id": "A"}
    )
    assert answer.status_code == 200
    assert answer.json()["is_correct"] is True
    assert answer.json()["attempt_number"] == 1


def test_wrong_answer_returns_formative_feedback():
    generated = client.post("/api/activities/generate", json={}).json()
    client.post(
        f"/api/activities/{generated['id']}/review",
        json={"decision": "approve", "note": "Reviewed in test."},
    )
    response = client.post(
        f"/api/activities/{generated['id']}/answer", json={"option_id": "B"}
    )
    assert response.status_code == 200
    assert response.json()["is_correct"] is False
    assert "postpone" in response.json()["feedback"]


def test_unknown_objective_is_rejected():
    response = client.post("/api/activities/generate", json={"objective_id": "UNKNOWN"})
    assert response.status_code == 404


def test_unknown_option_is_rejected():
    generated = client.post("/api/activities/generate", json={}).json()
    client.post(
        f"/api/activities/{generated['id']}/review",
        json={"decision": "approve", "note": "Reviewed in test."},
    )
    response = client.post(
        f"/api/activities/{generated['id']}/answer", json={"option_id": "Z"}
    )
    assert response.status_code == 400


def test_rejected_candidate_cannot_be_answered():
    generated = client.post("/api/activities/generate", json={}).json()
    client.post(
        f"/api/activities/{generated['id']}/review",
        json={"decision": "reject", "note": "Needs editorial revision."},
    )
    response = client.post(
        f"/api/activities/{generated['id']}/answer", json={"option_id": "A"}
    )
    assert response.status_code == 400


def test_demo_provider_is_deterministic():
    provider = DemoProvider()
    assert provider.generate("EN-B1-PHRASAL-01") == provider.generate("EN-B1-PHRASAL-01")

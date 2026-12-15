"""HTTP API and local browser entry point for the prototype."""
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .domain import AnswerRequest, GenerateRequest, ReviewRequest
from .providers import GenerationError, configured_provider
from .workflow import LearningWorkflow, WorkflowError

BASE_DIR = Path(__file__).resolve().parent
workflow = LearningWorkflow(configured_provider())
app = FastAPI(title="AI-Powered Language Learning Prototype",
              description="A bounded generation and human-review workflow for B1 practice.",
              version="0.1.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "provider": workflow.provider.name}

@app.post("/api/activities/generate")
def generate_activity(request: GenerateRequest):
    try:
        record = workflow.generate(request.objective_id)
    except WorkflowError as exc:
        raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc
    except GenerationError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return record.model_dump()

@app.get("/api/activities/{activity_id}")
def get_activity(activity_id: str):
    try:
        return workflow.get(activity_id).model_dump()
    except WorkflowError as exc:
        raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc

@app.post("/api/activities/{activity_id}/review")
def review_activity(activity_id: str, request: ReviewRequest):
    try:
        return workflow.review(activity_id, request).model_dump()
    except WorkflowError as exc:
        raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc

@app.post("/api/activities/{activity_id}/answer")
def submit_answer(activity_id: str, request: AnswerRequest):
    try:
        return workflow.answer(activity_id, request)
    except WorkflowError as exc:
        raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc

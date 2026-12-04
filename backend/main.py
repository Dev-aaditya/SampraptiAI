"""FastAPI application entry point."""

from fastapi import FastAPI

from backend.api.consultation import router as consultation_router
from backend.services.session_service import SessionService

app = FastAPI(title="SampraptiAI API", version="0.1.0", description="Milestone 1 foundation")
app.include_router(consultation_router)


@app.on_event("startup")
def initialize_database() -> None:
    SessionService.initialize()


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "milestone": "M1"}

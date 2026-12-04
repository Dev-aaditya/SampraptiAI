"""Milestone 1 consultation creation endpoint."""

from fastapi import APIRouter

from backend.models.consultation import (
    ConsultationSession,
    ConsultationStartRequest,
    ConsultationStartResponse,
    ConsultationState,
    RituContext,
)
from backend.services.session_service import SessionService

router = APIRouter(prefix="/consultation", tags=["consultation"])


@router.post("/start", response_model=ConsultationStartResponse, status_code=201)
def start_consultation(payload: ConsultationStartRequest) -> ConsultationStartResponse:
    session = ConsultationSession(
        language=payload.language,
        complaint=payload.complaint,
        region=payload.region,
        max_questions=payload.max_questions,
        state=ConsultationState.INITIAL,
        ritu_context=RituContext(region=payload.region),
    )
    SessionService().create(session)
    message = (
        "Consultation session created. Safety and seasonal context have not yet been assessed."
        if payload.language == "en"
        else "परामर्श सत्र बनाया गया है। सुरक्षा और ऋतु संदर्भ का अभी आकलन नहीं हुआ है।"
    )
    return ConsultationStartResponse(session=session, message=message)

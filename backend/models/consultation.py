"""Core consultation schemas for Milestone 1."""

from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class ConsultationState(StrEnum):
    INITIAL = "INITIAL"
    SAFETY_CHECK = "SAFETY_CHECK"
    RITU_CONFIRM = "RITU_CONFIRM"
    QUESTIONING = "QUESTIONING"
    SUFFICIENCY_CHECK = "SUFFICIENCY_CHECK"
    REASONING = "REASONING"
    REPORT_READY = "REPORT_READY"
    STOPPED = "STOPPED"


class RituContext(BaseModel):
    """Season context stays unclassified until a reviewed mapping exists."""

    region: str
    date: str | None = None
    detected_ritu: str | None = None
    current_weather: str | None = None
    source: str = "not_assessed"
    confidence: str = "unknown"
    needs_confirmation: bool = True


class EvidenceEntry(BaseModel):
    claim: str
    proof: list[str] = Field(default_factory=list)
    source_type: str
    reference_id: str | None = None
    confidence: str
    explanation: str


class SampraptiStage(BaseModel):
    name: str
    interpretation: str | None = None
    status: str = "undetermined"
    evidence: list[EvidenceEntry] = Field(default_factory=list)


class SampraptiResult(BaseModel):
    stages: list[SampraptiStage] = Field(default_factory=list)
    outcome: str = "not_assessed"


class ConsultationStartRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    language: str = Field(pattern=r"^(en|hi)$")
    complaint: str = Field(min_length=1, max_length=4000)
    region: str = Field(min_length=1, max_length=200)
    max_questions: int = Field(default=6, ge=1, le=20)


class ConsultationSession(BaseModel):
    model_config = ConfigDict(use_enum_values=True)

    id: UUID = Field(default_factory=uuid4)
    language: str
    complaint: str
    region: str
    state: ConsultationState = ConsultationState.INITIAL
    answers: dict[str, str] = Field(default_factory=dict)
    asked_question_ids: list[str] = Field(default_factory=list)
    question_count: int = 0
    max_questions: int = 6
    ritu_context: RituContext | None = None
    evidence: list[EvidenceEntry] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ConsultationStartResponse(BaseModel):
    session: ConsultationSession
    message: str

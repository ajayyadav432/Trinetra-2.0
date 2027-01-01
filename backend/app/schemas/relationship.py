from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid


class RelationshipType(str, Enum):
    SAME_ACTOR = "same_actor"
    SAME_INFRASTRUCTURE = "same_infrastructure"
    COMMUNICATES_WITH = "communicates_with"
    FINANCIAL_LINK = "financial_link"
    TECHNICAL_LINK = "technical_link"
    BEHAVIORAL_SIMILARITY = "behavioral_similarity"
    STYLOMETRIC_SIMILARITY = "stylometric_similarity"


class EvidenceClass(str, Enum):
    IDENTITY = "identity"
    STYLOMETRY = "stylometry"
    BEHAVIOR = "behavior"
    INFRASTRUCTURE = "infrastructure"
    FINANCIAL = "financial"
    TECHNICAL = "technical"


class RelationshipBase(BaseModel):
    from_entity_id: uuid.UUID
    to_entity_id: uuid.UUID
    type: RelationshipType
    confidence: float = Field(..., ge=0.0, le=1.0)
    evidence_refs: list[str] = Field(default_factory=list)
    evidence_classes: list[EvidenceClass] = Field(default_factory=list)
    source_reliability_summary: dict = Field(default_factory=dict)
    scoring_version: str = "1.0"
    metadata: dict = Field(default_factory=dict)


class RelationshipCreate(RelationshipBase):
    pass


class RelationshipResponse(RelationshipBase, ConfigDict):
    id: uuid.UUID
    relationship_id: str
    generated_at: datetime
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CandidateLinkStatus(str, Enum):
    CANDIDATE = "candidate"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    WATCH = "watch"
    NEEDS_EVIDENCE = "needs_evidence"


class ConfidenceBand(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class CandidateLinkBase(BaseModel):
    case_id: uuid.UUID
    entity_a_id: uuid.UUID
    entity_b_id: uuid.UUID
    status: CandidateLinkStatus = CandidateLinkStatus.CANDIDATE
    confidence_band: ConfidenceBand
    score: float = Field(..., ge=0.0, le=1.0)
    supporting_evidence: list[dict] = Field(default_factory=list)
    contradicting_evidence: list[dict] = Field(default_factory=list)
    source_reliability_summary: dict = Field(default_factory=dict)
    independence_score: float = Field(default=0.0, ge=0.0, le=1.0)
    scoring_version: str = "1.0"
    analyst_notes: Optional[str] = None


class CandidateLinkCreate(CandidateLinkBase):
    pass


class CandidateLinkUpdate(BaseModel):
    status: Optional[CandidateLinkStatus] = None
    confidence_band: Optional[ConfidenceBand] = None
    score: Optional[float] = Field(None, ge=0.0, le=1.0)
    supporting_evidence: Optional[list[dict]] = None
    contradicting_evidence: Optional[list[dict]] = None
    source_reliability_summary: Optional[dict] = None
    independence_score: Optional[float] = Field(None, ge=0.0, le=1.0)
    analyst_notes: Optional[str] = None


class CandidateLinkResponse(CandidateLinkBase, ConfigDict):
    id: uuid.UUID
    candidate_id: str
    generated_at: datetime
    disposed_at: Optional[datetime] = None
    disposed_by: Optional[uuid.UUID] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CandidateLinkListResponse(BaseModel):
    items: list[CandidateLinkResponse]
    total: int
    page: int
    page_size: int
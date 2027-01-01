from sqlalchemy import String, Text, Enum as SQLEnum, ForeignKey, Index, JSON, DateTime, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin
from datetime import datetime
from enum import Enum as PyEnum
import uuid


class RelationshipType(PyEnum):
    SAME_ACTOR = "same_actor"
    SAME_INFRASTRUCTURE = "same_infrastructure"
    COMMUNICATES_WITH = "communicates_with"
    FINANCIAL_LINK = "financial_link"
    TECHNICAL_LINK = "technical_link"
    BEHAVIORAL_SIMILARITY = "behavioral_similarity"
    STYLOMETRIC_SIMILARITY = "stylometric_similarity"


class EvidenceClass(PyEnum):
    IDENTITY = "identity"
    STYLOMETRY = "stylometry"
    BEHAVIOR = "behavior"
    INFRASTRUCTURE = "infrastructure"
    FINANCIAL = "financial"
    TECHNICAL = "technical"


class Relationship(Base, TimestampMixin):
    __tablename__ = "relationships"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    relationship_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    from_entity_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("entities.id"), nullable=False, index=True)
    to_entity_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("entities.id"), nullable=False, index=True)
    type: Mapped[RelationshipType] = mapped_column(SQLEnum(RelationshipType), nullable=False, index=True)
    confidence: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    evidence_refs: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    evidence_classes: Mapped[list[EvidenceClass]] = mapped_column(JSON, default=list, nullable=False)
    source_reliability_summary: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    scoring_version: Mapped[str] = mapped_column(String(20), default="1.0", nullable=False)
    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    __table_args__ = (
        Index("ix_relationships_from_type", "from_entity_id", "type"),
        Index("ix_relationships_to_type", "to_entity_id", "type"),
        Index("ix_relationships_confidence", "confidence"),
    )


class CandidateLinkStatus(PyEnum):
    CANDIDATE = "candidate"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    WATCH = "watch"
    NEEDS_EVIDENCE = "needs_evidence"


class ConfidenceBand(PyEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class CandidateLink(Base, TimestampMixin):
    __tablename__ = "candidate_links"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    candidate_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    case_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id"), nullable=False, index=True)
    entity_a_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("entities.id"), nullable=False, index=True)
    entity_b_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("entities.id"), nullable=False, index=True)
    status: Mapped[CandidateLinkStatus] = mapped_column(SQLEnum(CandidateLinkStatus), default=CandidateLinkStatus.CANDIDATE, nullable=False)
    confidence_band: Mapped[ConfidenceBand] = mapped_column(SQLEnum(ConfidenceBand), nullable=False)
    score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    supporting_evidence: Mapped[list[dict]] = mapped_column(JSON, default=list, nullable=False)
    contradicting_evidence: Mapped[list[dict]] = mapped_column(JSON, default=list, nullable=False)
    source_reliability_summary: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    independence_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    scoring_version: Mapped[str] = mapped_column(String(20), default="1.0", nullable=False)
    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    analyst_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    disposed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    disposed_by: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("analysts.id"), nullable=True)

    case = relationship("Case", back_populates="candidate_links", lazy="selectin")

    __table_args__ = (
        Index("ix_candidate_links_case_status", "case_id", "status"),
        Index("ix_candidate_links_entities", "entity_a_id", "entity_b_id"),
        Index("ix_candidate_links_score", "score"),
    )
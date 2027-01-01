from sqlalchemy import String, Text, Enum as SQLEnum, ForeignKey, Index, JSON, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin
from datetime import datetime
from enum import Enum as PyEnum
import uuid


class ObservationStatus(PyEnum):
    RAW = "raw"
    NORMALIZED = "normalized"
    DEDUPLICATED = "deduplicated"
    ENTITIES_EXTRACTED = "entities_extracted"
    PROCESSED = "processed"
    ERROR = "error"


class Observation(Base, TimestampMixin):
    __tablename__ = "observations"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    observation_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    case_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id"), nullable=False, index=True)
    source_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("sources.id"), nullable=False, index=True)
    raw_hash: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    content_ref: Mapped[str | None] = mapped_column(String(500), nullable=True)
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    status: Mapped[ObservationStatus] = mapped_column(SQLEnum(ObservationStatus), default=ObservationStatus.RAW, nullable=False)
    normalization_version: Mapped[str] = mapped_column(String(20), default="1.0", nullable=False)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)

    case = relationship("Case", back_populates="observations", lazy="selectin")
    source = relationship("Source", back_populates="observations", lazy="selectin")
    entities = relationship("Entity", back_populates="observation", lazy="selectin")

    __table_args__ = (
        Index("ix_observations_case_status", "case_id", "status"),
        Index("ix_observations_source_observed", "source_id", "observed_at"),
        Index("ix_observations_raw_hash", "raw_hash"),
    )


class EntityType(PyEnum):
    HANDLE = "handle"
    PGP_KEY = "pgp_key"
    WALLET = "wallet"
    POST = "post"
    PERSONA = "persona"
    INFRASTRUCTURE = "infrastructure"


class Entity(Base, TimestampMixin):
    __tablename__ = "entities"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    entity_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    observation_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("observations.id"), nullable=False, index=True)
    type: Mapped[EntityType] = mapped_column(SQLEnum(EntityType), nullable=False, index=True)
    value: Mapped[str] = mapped_column(String(500), nullable=False)
    normalized_value: Mapped[str] = mapped_column(String(500), nullable=True, index=True)
    source_offset_start: Mapped[int | None] = mapped_column(nullable=True)
    source_offset_end: Mapped[int | None] = mapped_column(nullable=True)
    confidence: Mapped[float] = mapped_column(default=1.0, nullable=False)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    observation = relationship("Observation", back_populates="entities", lazy="selectin")

    __table_args__ = (
        Index("ix_entities_type_normalized", "type", "normalized_value"),
        Index("ix_entities_observation_type", "observation_id", "type"),
    )
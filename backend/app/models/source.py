from sqlalchemy import String, Text, Enum as SQLEnum, ForeignKey, Index, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin
from datetime import datetime
from enum import Enum as PyEnum
import uuid


class SourceType(PyEnum):
    API = "api"
    CRAWLER = "crawler"
    FEED = "feed"
    MANUAL = "manual"
    SYNTHETIC = "synthetic"


class SourceReliability(PyEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    UNKNOWN = "unknown"


class Source(Base, TimestampMixin):
    __tablename__ = "sources"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    source_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[SourceType] = mapped_column(SQLEnum(SourceType), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    reliability: Mapped[SourceReliability] = mapped_column(SQLEnum(SourceReliability), default=SourceReliability.UNKNOWN, nullable=False)
    configuration: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    last_successful_run: Mapped[datetime | None] = mapped_column(nullable=True)
    last_error: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    terms_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    observations = relationship("Observation", back_populates="source", lazy="selectin")

    __table_args__ = (
        Index("ix_sources_type_active", "type", "is_active"),
    )
from sqlalchemy import String, Text, Enum as SQLEnum, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin
from datetime import datetime
from enum import Enum as PyEnum
import uuid


class CaseStatus(PyEnum):
    OPEN = "open"
    ACTIVE = "active"
    CLOSED = "closed"
    ARCHIVED = "archived"


class Case(Base, TimestampMixin):
    __tablename__ = "cases"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    case_id: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[CaseStatus] = mapped_column(SQLEnum(CaseStatus), default=CaseStatus.OPEN, nullable=False)
    analyst_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("analysts.id"), nullable=True)
    date_range_start: Mapped[datetime | None] = mapped_column(nullable=True)
    date_range_end: Mapped[datetime | None] = mapped_column(nullable=True)
    scoring_version: Mapped[str] = mapped_column(String(20), default="1.0", nullable=False)

    observations = relationship("Observation", back_populates="case", lazy="selectin")
    candidate_links = relationship("CandidateLink", back_populates="case", lazy="selectin")
    dispositions = relationship("AnalystDisposition", back_populates="case", lazy="selectin")
    audit_logs = relationship("AuditLog", back_populates="case", lazy="selectin")

    __table_args__ = (
        Index("ix_cases_status_created", "status", "created_at"),
    )
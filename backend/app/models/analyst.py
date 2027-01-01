from sqlalchemy import String, Text, Enum as SQLEnum, ForeignKey, Index, JSON, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin
from datetime import datetime
from enum import Enum as PyEnum
import uuid


class DispositionAction(PyEnum):
    ACCEPT = "accept"
    REJECT = "reject"
    WATCH = "watch"
    NEEDS_EVIDENCE = "needs_evidence"


class AnalystDisposition(Base, TimestampMixin):
    __tablename__ = "analyst_dispositions"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    disposition_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    case_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("cases.id"), nullable=False, index=True)
    candidate_link_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("candidate_links.id"), nullable=False, index=True)
    analyst_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("analysts.id"), nullable=False, index=True)
    action: Mapped[DispositionAction] = mapped_column(SQLEnum(DispositionAction), nullable=False)
    rationale: Mapped[str] = mapped_column(Text, nullable=False)
    evidence_reviewed: Mapped[list[str]] = mapped_column(JSON, default=list, nullable=False)
    previous_status: Mapped[str] = mapped_column(String(50), nullable=False)
    new_status: Mapped[str] = mapped_column(String(50), nullable=False)

    case = relationship("Case", back_populates="dispositions", lazy="selectin")

    __table_args__ = (
        Index("ix_dispositions_case_analyst", "case_id", "analyst_id"),
        Index("ix_dispositions_candidate", "candidate_link_id"),
    )


class AuditAction(PyEnum):
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    DISPOSITION = "disposition"
    INGESTION = "ingestion"
    SCORING = "scoring"
    EXPORT = "export"


class AuditLog(Base, TimestampMixin):
    __tablename__ = "audit_logs"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    log_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    case_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("cases.id"), nullable=True, index=True)
    analyst_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("analysts.id"), nullable=True, index=True)
    action: Mapped[AuditAction] = mapped_column(SQLEnum(AuditAction), nullable=False, index=True)
    entity_type: Mapped[str] = mapped_column(String(50), nullable=False)
    entity_id: Mapped[str] = mapped_column(String(100), nullable=False)
    changes: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    ip_address: Mapped[str | None] = mapped_column(String(45), nullable=True)
    user_agent: Mapped[str | None] = mapped_column(Text, nullable=True)

    case = relationship("Case", back_populates="audit_logs", lazy="selectin")

    __table_args__ = (
        Index("ix_audit_logs_case_action", "case_id", "action"),
        Index("ix_audit_logs_entity", "entity_type", "entity_id"),
        Index("ix_audit_logs_created", "created_at"),
    )


class Analyst(Base, TimestampMixin):
    __tablename__ = "analysts"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    analyst_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    role: Mapped[str] = mapped_column(String(50), default="analyst", nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)

    __table_args__ = (
        Index("ix_analysts_email", "email"),
    )
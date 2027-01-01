from sqlalchemy import String, Text, Enum as SQLEnum, ForeignKey, Index, JSON, DateTime, Float, ARRAY
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base, TimestampMixin
from datetime import datetime
from enum import Enum as PyEnum
import uuid
from pgvector.sqlalchemy import Vector


class Handle(Base, TimestampMixin):
    __tablename__ = "handles"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    handle_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    normalized_handle: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    aliases: Mapped[list[str]] = mapped_column(ARRAY(String(255)), default=list, nullable=False)
    source_references: Mapped[list[str]] = mapped_column(ARRAY(String(100)), default=list, nullable=False)
    first_seen: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    last_seen: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    __table_args__ = (
        Index("ix_handles_normalized", "normalized_handle"),
        Index("ix_handles_first_seen", "first_seen"),
    )


class PGPKey(Base, TimestampMixin):
    __tablename__ = "pgp_keys"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    key_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    fingerprint: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    key_type: Mapped[str] = mapped_column(String(50), nullable=True)
    key_size: Mapped[int | None] = mapped_column(nullable=True)
    user_ids: Mapped[list[str]] = mapped_column(ARRAY(String(255)), default=list, nullable=False)
    first_seen: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    last_seen: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    source_references: Mapped[list[str]] = mapped_column(ARRAY(String(100)), default=list, nullable=False)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    __table_args__ = (
        Index("ix_pgp_keys_fingerprint", "fingerprint"),
        Index("ix_pgp_keys_first_seen", "first_seen"),
    )


class Wallet(Base, TimestampMixin):
    __tablename__ = "wallets"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    wallet_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    address_hash: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    display_address: Mapped[str] = mapped_column(String(100), nullable=False)
    chain: Mapped[str] = mapped_column(String(50), nullable=False)
    first_seen: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    last_seen: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    source_references: Mapped[list[str]] = mapped_column(ARRAY(String(100)), default=list, nullable=False)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    __table_args__ = (
        Index("ix_wallets_chain_address", "chain", "address_hash"),
        Index("ix_wallets_first_seen", "first_seen"),
    )


class Post(Base, TimestampMixin):
    __tablename__ = "posts"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    post_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    text_ref: Mapped[str] = mapped_column(String(500), nullable=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    author_handle: Mapped[str] = mapped_column(String(255), nullable=True, index=True)
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    source_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("sources.id"), nullable=False, index=True)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    stylometry_features: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    embedding: Mapped[list[float] | None] = mapped_column(Vector(384), nullable=True)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    __table_args__ = (
        Index("ix_posts_author_observed", "author_handle", "observed_at"),
        Index("ix_posts_source_observed", "source_id", "observed_at"),
    )


class Persona(Base, TimestampMixin):
    __tablename__ = "personas"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    persona_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    feature_profile: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    embedding: Mapped[list[float] | None] = mapped_column(Vector(384), nullable=True)
    behavior_summary: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    associated_handles: Mapped[list[str]] = mapped_column(ARRAY(String(255)), default=list, nullable=False)
    associated_pgp_keys: Mapped[list[str]] = mapped_column(ARRAY(String(64)), default=list, nullable=False)
    associated_wallets: Mapped[list[str]] = mapped_column(ARRAY(String(64)), default=list, nullable=False)
    confidence: Mapped[float] = mapped_column(default=0.0, nullable=False)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    __table_args__ = (
        Index("ix_personas_confidence", "confidence"),
    )


class InfrastructureIndicator(Base, TimestampMixin):
    __tablename__ = "infrastructure_indicators"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    indicator_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    value: Mapped[str] = mapped_column(String(500), nullable=False)
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    source_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("sources.id"), nullable=False, index=True)
    evidence: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)
    metadata: Mapped[dict] = mapped_column(JSON, default=dict, nullable=False)

    __table_args__ = (
        Index("ix_infra_type_value", "type", "value"),
        Index("ix_infra_source_observed", "source_id", "observed_at"),
    )
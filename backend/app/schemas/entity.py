from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid


class EntityType(str, Enum):
    HANDLE = "handle"
    PGP_KEY = "pgp_key"
    WALLET = "wallet"
    POST = "post"
    PERSONA = "persona"
    INFRASTRUCTURE = "infrastructure"


class EntityBase(BaseModel):
    entity_id: str = Field(..., min_length=1, max_length=100)
    observation_id: uuid.UUID
    type: EntityType
    value: str = Field(..., min_length=1, max_length=500)
    normalized_value: Optional[str] = None
    source_offset_start: Optional[int] = None
    source_offset_end: Optional[int] = None
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    metadata: dict = Field(default_factory=dict)


class EntityCreate(EntityBase):
    pass


class EntityResponse(EntityBase, ConfigDict):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class HandleBase(BaseModel):
    normalized_handle: str = Field(..., min_length=1, max_length=255)
    aliases: list[str] = Field(default_factory=list)
    source_references: list[str] = Field(default_factory=list)
    first_seen: datetime
    last_seen: datetime
    metadata: dict = Field(default_factory=dict)


class HandleCreate(HandleBase):
    pass


class HandleResponse(HandleBase, ConfigDict):
    id: uuid.UUID
    handle_id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PGPKeyBase(BaseModel):
    fingerprint: str = Field(..., min_length=1, max_length=64)
    key_type: Optional[str] = None
    key_size: Optional[int] = None
    user_ids: list[str] = Field(default_factory=list)
    first_seen: datetime
    last_seen: datetime
    source_references: list[str] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)


class PGPKeyCreate(PGPKeyBase):
    pass


class PGPKeyResponse(PGPKeyBase, ConfigDict):
    id: uuid.UUID
    key_id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class WalletBase(BaseModel):
    address_hash: str = Field(..., min_length=1, max_length=64)
    display_address: str = Field(..., min_length=1, max_length=100)
    chain: str = Field(..., min_length=1, max_length=50)
    first_seen: datetime
    last_seen: datetime
    source_references: list[str] = Field(default_factory=list)
    metadata: dict = Field(default_factory=dict)


class WalletCreate(WalletBase):
    pass


class WalletResponse(WalletBase, ConfigDict):
    id: uuid.UUID
    wallet_id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PostBase(BaseModel):
    text_ref: Optional[str] = None
    content: str = Field(..., min_length=1)
    author_handle: Optional[str] = None
    observed_at: datetime
    source_id: uuid.UUID
    language: str = Field(default="en", min_length=2, max_length=10)
    stylometry_features: dict = Field(default_factory=dict)
    metadata: dict = Field(default_factory=dict)


class PostCreate(PostBase):
    pass


class PostResponse(PostBase, ConfigDict):
    id: uuid.UUID
    post_id: str
    embedding: Optional[list[float]] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PersonaBase(BaseModel):
    name: Optional[str] = None
    feature_profile: dict = Field(default_factory=dict)
    behavior_summary: dict = Field(default_factory=dict)
    associated_handles: list[str] = Field(default_factory=list)
    associated_pgp_keys: list[str] = Field(default_factory=list)
    associated_wallets: list[str] = Field(default_factory=list)
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    metadata: dict = Field(default_factory=dict)


class PersonaCreate(PersonaBase):
    pass


class PersonaResponse(PersonaBase, ConfigDict):
    id: uuid.UUID
    persona_id: str
    embedding: Optional[list[float]] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class InfrastructureIndicatorBase(BaseModel):
    type: str = Field(..., min_length=1, max_length=50)
    value: str = Field(..., min_length=1, max_length=500)
    observed_at: datetime
    source_id: uuid.UUID
    evidence: dict = Field(default_factory=dict)
    metadata: dict = Field(default_factory=dict)


class InfrastructureIndicatorCreate(InfrastructureIndicatorBase):
    pass


class InfrastructureIndicatorResponse(InfrastructureIndicatorBase, ConfigDict):
    id: uuid.UUID
    indicator_id: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
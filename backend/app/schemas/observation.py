from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid


class ObservationStatus(str, Enum):
    RAW = "raw"
    NORMALIZED = "normalized"
    DEDUPLICATED = "deduplicated"
    ENTITIES_EXTRACTED = "entities_extracted"
    PROCESSED = "processed"
    ERROR = "error"


class ObservationBase(BaseModel):
    observation_id: str = Field(..., min_length=1, max_length=100)
    case_id: uuid.UUID
    source_id: uuid.UUID
    raw_hash: str = Field(..., min_length=64, max_length=64)
    content: str = Field(..., min_length=1)
    content_ref: Optional[str] = None
    observed_at: datetime
    metadata: dict = Field(default_factory=dict)


class ObservationCreate(ObservationBase):
    pass


class ObservationUpdate(BaseModel):
    status: Optional[ObservationStatus] = None
    normalization_version: Optional[str] = None
    metadata: Optional[dict] = None
    error_message: Optional[str] = None


class ObservationResponse(ObservationBase, ConfigDict):
    id: uuid.UUID
    status: ObservationStatus
    normalization_version: str
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ObservationListResponse(BaseModel):
    items: list[ObservationResponse]
    total: int
    page: int
    page_size: int
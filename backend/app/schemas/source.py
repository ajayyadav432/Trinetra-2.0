from pydantic import BaseModel, Field, ConfigDict, HttpUrl
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid


class SourceType(str, Enum):
    API = "api"
    CRAWLER = "crawler"
    FEED = "feed"
    MANUAL = "manual"
    SYNTHETIC = "synthetic"


class SourceReliability(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    UNKNOWN = "unknown"


class SourceBase(BaseModel):
    source_id: str = Field(..., min_length=1, max_length=100)
    name: str = Field(..., min_length=1, max_length=255)
    type: SourceType
    description: Optional[str] = None
    reliability: SourceReliability = SourceReliability.UNKNOWN
    configuration: dict = Field(default_factory=dict)
    terms_url: Optional[HttpUrl] = None


class SourceCreate(SourceBase):
    pass


class SourceUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    reliability: Optional[SourceReliability] = None
    configuration: Optional[dict] = None
    terms_url: Optional[HttpUrl] = None
    is_active: Optional[bool] = None


class SourceResponse(SourceBase, ConfigDict):
    id: uuid.UUID
    last_successful_run: Optional[datetime] = None
    last_error: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SourceListResponse(BaseModel):
    items: list[SourceResponse]
    total: int
    page: int
    page_size: int
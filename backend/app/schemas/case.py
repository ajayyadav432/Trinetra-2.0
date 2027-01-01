from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid


class CaseStatus(str, Enum):
    OPEN = "open"
    ACTIVE = "active"
    CLOSED = "closed"
    ARCHIVED = "archived"


class CaseBase(BaseModel):
    case_id: str = Field(..., min_length=1, max_length=50)
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    status: CaseStatus = CaseStatus.OPEN
    analyst_id: Optional[uuid.UUID] = None
    date_range_start: Optional[datetime] = None
    date_range_end: Optional[datetime] = None


class CaseCreate(CaseBase):
    pass


class CaseUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    status: Optional[CaseStatus] = None
    analyst_id: Optional[uuid.UUID] = None
    date_range_start: Optional[datetime] = None
    date_range_end: Optional[datetime] = None


class CaseResponse(CaseBase, IDMixin):
    scoring_version: str

    model_config = ConfigDict(from_attributes=True)


class CaseListResponse(BaseModel):
    items: list[CaseResponse]
    total: int
    page: int
    page_size: int
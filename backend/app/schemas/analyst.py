from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid


class DispositionAction(str, Enum):
    ACCEPT = "accept"
    REJECT = "reject"
    WATCH = "watch"
    NEEDS_EVIDENCE = "needs_evidence"


class AnalystDispositionBase(BaseModel):
    case_id: uuid.UUID
    candidate_link_id: uuid.UUID
    action: DispositionAction
    rationale: str = Field(..., min_length=1)
    evidence_reviewed: list[str] = Field(default_factory=list)
    previous_status: str
    new_status: str


class AnalystDispositionCreate(AnalystDispositionBase):
    pass


class AnalystDispositionResponse(AnalystDispositionBase, ConfigDict):
    id: uuid.UUID
    disposition_id: str
    analyst_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AuditAction(str, Enum):
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    DISPOSITION = "disposition"
    INGESTION = "ingestion"
    SCORING = "scoring"
    EXPORT = "export"


class AuditLogBase(BaseModel):
    action: AuditAction
    entity_type: str
    entity_id: str
    changes: dict = Field(default_factory=dict)
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None


class AuditLogCreate(AuditLogBase):
    pass


class AuditLogResponse(AuditLogBase, ConfigDict):
    id: uuid.UUID
    log_id: str
    case_id: Optional[uuid.UUID] = None
    analyst_id: Optional[uuid.UUID] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AnalystBase(BaseModel):
    analyst_id: str = Field(..., min_length=1, max_length=100)
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    role: str = Field(default="analyst", min_length=1, max_length=50)


class AnalystCreate(AnalystBase):
    pass


class AnalystUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    role: Optional[str] = Field(None, min_length=1, max_length=50)
    is_active: Optional[bool] = None


class AnalystResponse(AnalystBase, ConfigDict):
    id: uuid.UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
import uuid


class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class IDMixin(BaseModel):
    id: uuid.UUID


class TimestampMixin(BaseModel):
    created_at: datetime
    updated_at: datetime
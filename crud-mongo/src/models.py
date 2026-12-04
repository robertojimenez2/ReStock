from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class MaterialStatus(StrEnum):
    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    REJECTED = "REJECTED"


class MaterialBase(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    category: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: MaterialStatus = MaterialStatus.ACTIVE


class MaterialCreate(MaterialBase):
    model_config = ConfigDict(extra="forbid")


class MaterialUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    category: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: MaterialStatus | None = None

    model_config = ConfigDict(extra="forbid")


class MaterialOut(MaterialBase):
    id: str
    created_at: datetime
    updated_at: datetime

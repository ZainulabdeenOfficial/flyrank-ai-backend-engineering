from datetime import datetime, timezone
from uuid import UUID, uuid4

from pydantic import BaseModel


class Item(BaseModel):
    id: UUID
    name: str
    description: str | None = None
    created_at: datetime


class ItemCreate(BaseModel):
    name: str
    description: str | None = None


class ItemUpdate(BaseModel):
    name: str | None = None
    description: str | None = None

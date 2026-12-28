from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class EventBase(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True, alias_generator=to_camel)


class EventCreate(EventBase):
    name: str
    description: str
    date: datetime


class EventPublic(EventBase):
    id: UUID
    name: str
    description: str
    date: datetime
    created_at: datetime
    updated_at: datetime

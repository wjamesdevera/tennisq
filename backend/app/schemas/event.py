from __future__ import annotations

import uuid
from datetime import date as date_type
from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel

if TYPE_CHECKING:
    pass


class Event(BaseModel):
    name: str
    description: str
    max_players: int = Field(ge=2, le=50)
    date: date_type

    model_config = ConfigDict(from_attributes=True, populate_by_name=True, alias_generator=to_camel)
    # match_logs: List["MatchLog"] = Field(default_factory=list)
    # players: List["Player"] = Field(default_factory=list)


class CreateEvent(Event):
    pass


class ReadEvent(Event):
    id: uuid.UUID
    created_at: datetime | None = None
    updated_at: datetime | None = None

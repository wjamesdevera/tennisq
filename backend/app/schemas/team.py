from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, ConfigDict, Field

if TYPE_CHECKING:
    from .player import Player


class Team(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    players: list["Player"] = Field(default_factory=list)
    created_at: datetime | None = None
    updated_at: datetime | None = None

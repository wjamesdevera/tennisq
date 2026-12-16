from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator
from pydantic.alias_generators import to_camel
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .event import Event
    from .team import Team


class MatchCategory(StrEnum):
    MENS_SINGLES = "mens_singles"
    MENS_DOUBLES = "mens_doubles"
    WOMENS_SINGLES = "womens_singles"
    WOMENS_DOUBLES = "womens_doubles"
    MIXED_DOUBLES = "mixed_doubles"
    ANY = "any"


class MatchLog(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category_id: int | None = None
    event_id: int | None = None
    team_a_id: int | None = None
    team_b_id: int | None = None
    team_a: Team | None = None
    team_b: Team | None = None
    event: Event | None = None
    sets: List["Set"] = Field(default_factory=list)
    created_at: datetime | None = None
    updated_at: datetime | None = None


class Set(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    set_number: int
    team_a_score: int
    team_b_score: int
    created_at: datetime | None = None
    updated_at: datetime | None = None
    match_id: int | None = None
    match_log: MatchLog | None = None


class MatchSetIn(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        alias_generator=to_camel,
        populate_by_name=True
    )

    set_number: int = Field(gt=0)
    team_a_score: int = Field(gt=0)
    team_b_score: int = Field(gt=0)


class MatchLogIn(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        alias_generator=to_camel,
        populate_by_name=True
    )

    team_a: List[UUID]
    team_b: List[UUID]
    sets: List[MatchSetIn]

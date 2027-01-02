from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, field_validator
from pydantic.alias_generators import to_camel


class PlayerBase(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True, alias_generator=to_camel)


class PlayerPublic(PlayerBase):
    id: UUID
    name: str
    is_active: bool
    matches_won: int
    matches_lost: int
    matches_played: int
    created_at: datetime
    updated_at: datetime

    @field_validator(field="name", mode="after")
    @classmethod
    def title_case(cls, value: str) -> str:
        return value.title()


class PlayerPublicList(PlayerPublic):
    rank: int


class PlayerCreate(PlayerBase):
    name: str

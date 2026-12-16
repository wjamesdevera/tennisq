from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from pydantic.functional_serializers import field_serializer


class PlayerBase(BaseModel):
    model_config = ConfigDict(from_attributes=True,
                              populate_by_name=True, alias_generator=to_camel)


class PlayerPublic(PlayerBase):
    id: UUID
    name: str
    is_active: bool
    matches_won: int
    matches_lost: int
    matches_played: int
    created_at: datetime
    updated_at: datetime


class PlayerPublicList(PlayerPublic):
    rank: int


class PlayerCreate(PlayerBase):
    name: str

from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class MatchBase(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True, alias_generator=to_camel)


class MatchIn(MatchBase):
    team_a: list[UUID] = Field(default_factory=list)
    team_b: list[UUID] = Field(default_factory=list)

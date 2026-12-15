
from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict


class Category(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    created_at: datetime | None = None
    updated_at: datetime | None = None


class MatchCategory(StrEnum):
    MENS_SINGLES = "mens_singles"
    MENS_DOUBLES = "mens_doubles"
    WOMENS_SINGLES = "womens_singles"
    WOMENS_DOUBLES = "womens_doubles"
    MIXED_DOUBLES = "mixed_doubles"
    ANY = "any"

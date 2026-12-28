import uuid
from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING

from sqlalchemy import Column, DateTime, ForeignKey, Index, Integer, String, Table, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.base import Base

if TYPE_CHECKING:
    from app.domain.events.models import Event
    from app.domain.players.models import Player


team_player = Table(
    "team_player",
    Base.metadata,
    Column("team_id", ForeignKey("teams.id"), primary_key=True),
    Column("player_id", ForeignKey("players.id"), primary_key=True),
)


class MatchCategory(StrEnum):
    MENS_SINGLES = "mens_singles"
    MENS_DOUBLES = "mens_doubles"
    WOMENS_SINGLES = "womens_singles"
    WOMENS_DOUBLES = "womens_doubles"
    MIXED_DOUBLES = "mixed_doubles"

    @property
    def label(self) -> str:
        """Human-readable display name"""
        return {
            self.MENS_SINGLES: "Men's Singles",
            self.MENS_DOUBLES: "Men's Doubles",
            self.WOMENS_SINGLES: "Women's Singles",
            self.WOMENS_DOUBLES: "Women's Doubles",
            self.MIXED_DOUBLES: "Mixed Doubles",
        }[self]

    @property
    def is_doubles(self) -> bool:
        return self in (self.MENS_DOUBLES, self.WOMENS_DOUBLES, self.MIXED_DOUBLES)

    @property
    def is_singles(self) -> bool:
        return self in (self.MENS_DOUBLES, self.WOMENS_DOUBLES)

    @property
    def players_per_team(self) -> int:
        return 2 if self.is_doubles else 1

    @property
    def gender_divisions(self) -> str:
        if self is self.MIXED_DOUBLES:
            return "mixed"
        return "men" if self.value.startswith("mens_") else "women"


class MatchStatus(StrEnum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    ON_PAUSE = "on_pause"
    COMPLETED = "completed"


class Match(Base):
    __tablename__ = "matches"

    __table_args__ = (Index("ix_matches_events", "event_id"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid(), primary_key=True, default=uuid.uuid4)
    status: Mapped[str] = mapped_column(String(50), server_default=MatchStatus.IN_PROGRESS.value)
    event_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("events.id"))
    event: Mapped["Event"] = relationship(back_populates="matches")

    sets: Mapped[list["Set"]] = relationship(back_populates="match", cascade="all, delete-orphan")
    teams: Mapped[list["Team"]] = relationship(back_populates="match", cascade="all, delete-orphan")

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class Set(Base):
    __tablename__ = "sets"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(), primary_key=True, default=uuid.uuid4)

    __table_args__ = (Index("ix_sets_match", "match_id"),)

    match_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"))
    match: Mapped["Match"] = relationship(back_populates="sets")
    set_number: Mapped[int]
    team_1_score: Mapped[int]
    team_2_score: Mapped[int]

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class Team(Base):
    __tablename__ = "teams"

    id: Mapped[uuid.UUID] = mapped_column(Uuid(), primary_key=True, default=uuid.uuid4)

    team_side: Mapped[int] = mapped_column(Integer())

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # relationship
    players: Mapped[list["Player"]] = relationship(secondary=team_player)

    match_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("matches.id", ondelete="CASCADE"))
    match: Mapped["Match"] = relationship(back_populates="teams")

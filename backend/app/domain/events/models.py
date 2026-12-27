import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Index,
    String,
    Table,
    Uuid,
    Date,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.base import Base

if TYPE_CHECKING:
    from app.domain.match.models import Match
    from app.domain.players.models import Player

event_player = Table(
    "event_player",
    Base.metadata,
    Column("event_id", ForeignKey("events.id"), primary_key=True),
    Column("player_id", ForeignKey("players.id"), primary_key=True),
)


class Event(Base):
    __tablename__ = "events"
    __table_args__ = (Index("ix_events_created_at", "created_at"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(String(200), nullable=True)
    date: Mapped[datetime] = mapped_column(Date, server_default=func.now())

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    matches: Mapped[list["Match"]] = relationship(back_populates="event")

    players: Mapped[list["Player"]] = relationship(
        secondary=event_player,
        back_populates="events",
    )

    def __repr__(self):
        return f"<Event(id={self.id}, name={self.name})>"

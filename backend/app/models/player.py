import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, Integer, String, Uuid, func, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.schema import Base

if TYPE_CHECKING:
    from app.models.event import EventORM
    from app.models.team import TeamORM


class PlayerORM(Base):
    __tablename__ = "players"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200))
    rank: Mapped[int] = mapped_column(Integer(), default=0)
    elo_rating: Mapped[int] = mapped_column(Integer(), server_default=text("'1200'"), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean(), server_default=text("true"), nullable=True)
    sex: Mapped[str] = mapped_column(String(10), nullable=True)
    games_won: Mapped[int] = mapped_column(Integer(), default=0)
    games_lost: Mapped[int] = mapped_column(Integer(), default=0)
    sets_won: Mapped[int] = mapped_column(Integer(), default=0)
    sets_lost: Mapped[int] = mapped_column(Integer(), default=0)
    matches_played: Mapped[int] = mapped_column(Integer(), default=0)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    teams: Mapped[list["TeamORM"]] = relationship(secondary="team_player", back_populates="players")
    events: Mapped[list["EventORM"]] = relationship(
        secondary="event_player", back_populates="players"
    )

    def __repr__(self):
        return f"<Player(id={self.id}, name={self.name})>"

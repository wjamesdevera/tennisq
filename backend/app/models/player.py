from typing import List, TYPE_CHECKING

from app.schemas.player import PlayerSex
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.db.schema import Base
from sqlalchemy import String, Integer, DateTime, func, Uuid, Boolean, text
from datetime import datetime
import uuid

if TYPE_CHECKING:
    from app.models.event import EventORM, event_player
    from app.models.team import TeamORM


class PlayerORM(Base):
    __tablename__ = "players"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200))
    rank: Mapped[int] = mapped_column(Integer(), default=0)
    elo_rating: Mapped[int] = mapped_column(
        Integer(), server_default=text("'1200'"), nullable=True)
    is_active: Mapped[bool] = mapped_column(
        Boolean(), server_default=text("true"), nullable=True)
    sex: Mapped[str] = mapped_column(String(10), nullable=True)
    games_won: Mapped[int] = mapped_column(Integer(), default=0)
    games_lost: Mapped[int] = mapped_column(Integer(), default=0)
    sets_won: Mapped[int] = mapped_column(Integer(), default=0)
    sets_lost: Mapped[int] = mapped_column(Integer(), default=0)
    matches_played: Mapped[int] = mapped_column(Integer(), default=0)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    teams: Mapped[List["TeamORM"]] = relationship(
        secondary="team_player",
        back_populates="players"
    )
    events: Mapped[List["EventORM"]] = relationship(
        secondary="event_player",
        back_populates="players"
    )

    def __repr__(self):
        return f"<Player(id={self.id}, name={self.name})>"

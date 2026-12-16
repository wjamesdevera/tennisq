import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, CheckConstraint, DateTime, Index, Integer, String, Uuid, func, text
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.base import Base

if TYPE_CHECKING:
    from app.domain.events.models import Event


class Player(Base):
    __tablename__ = "players"
    __table_args__ = (
        CheckConstraint("matches_won >= 0", name="ck_players_matches_won_nonnegative"),
        CheckConstraint("matches_lost >= 0", name="ck_players_matches_lost_nonnegative"),
        CheckConstraint("elo_rating >= 0", name="ck_players_elo_rating_nonnegative"),
        Index("ix_players_active_elo", "is_active", "elo_rating"),
        Index("ix_players_active_creation", "is_active", "created_at"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200))
    elo_rating: Mapped[int] = mapped_column(Integer(), server_default=text("1200"))
    is_active: Mapped[bool] = mapped_column(Boolean(), server_default=text("true"))
    matches_won: Mapped[int] = mapped_column(Integer(), server_default=text("0"), nullable=False)
    matches_lost: Mapped[int] = mapped_column(Integer(), server_default=text("0"), nullable=False)

    @hybrid_property
    def matches_played(self) -> int:
        return self.matches_won + self.matches_lost

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    # Relationship
    events: Mapped[list["Event"]] = relationship(secondary="event_player", back_populates="players")

    def __repr__(self):
        return f"<Player(id={self.id}, name={self.name})>"

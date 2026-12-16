from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.schema import Base
from app.schemas.match_log import MatchCategory

if TYPE_CHECKING:
    from app.models.event import EventORM
    from app.models.team import TeamORM


class MatchLogORM(Base):
    __tablename__ = "match_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category: Mapped[str] = mapped_column(String(25), default=MatchCategory.ANY, nullable=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    # Foreign Key

    event_id: Mapped[int] = mapped_column(
        Uuid, ForeignKey("events.id", ondelete="CASCADE"), nullable=False
    )

    team_a_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("teams.id", ondelete="CASCADE"), nullable=False
    )

    team_b_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("teams.id", ondelete="CASCADE"), nullable=False
    )

    # Relationship
    sets: Mapped[list["SetORM"]] = relationship(
        "SetORM", back_populates="match_log", cascade="all,delete-orphan"
    )

    event: Mapped["EventORM"] = relationship("EventORM", back_populates="match_logs")

    team_a: Mapped["TeamORM"] = relationship(
        "TeamORM", foreign_keys=[team_a_id], back_populates="matches_as_team_a"
    )

    team_b: Mapped["TeamORM"] = relationship(
        "TeamORM", foreign_keys=[team_b_id], back_populates="matches_as_team_b"
    )

    def __repr__(self):
        return f"<Match(id={self.id}>"


class SetORM(Base):
    __tablename__ = "sets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    set_number: Mapped[int] = mapped_column(Integer, default=1)
    team_a_score: Mapped[int] = mapped_column(Integer, default=0)
    team_b_score: Mapped[int] = mapped_column(Integer, default=0)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    # Foreign key
    match_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("match_logs.id", ondelete="CASCADE"), nullable=False
    )

    # Relationship
    match_log: Mapped["MatchLogORM"] = relationship("MatchLogORM", back_populates="sets")

    def __repr__(self):
        return f"<Set(id={self.id}, team_a={self.team_a_score}, team_b={self.team_b_score}>"

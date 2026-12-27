import uuid

from sqlalchemy import Sequence, func, select, insert

from app.api.dependencies import SessionDep
from app.domain.events.models import Event, event_player
from app.domain.events.schemas import EventCreate
from app.domain.players.models import Player
from datetime import datetime


class EventRepository():
    def __init__(self, session: SessionDep):
        self.session = session

    def add(self, event: Event) -> None:
        self.session.add(event)


def get_event(db: SessionDep, *, event_id: uuid.UUID) -> Event | None:
    stmt = select(Event).where(Event.id == event_id)
    return db.execute(stmt).scalar_one_or_none()


def get_event_players(
    db: SessionDep, *, event_id: uuid.UUID, limit: int = 10, offset: int = 0
) -> Sequence[tuple[Player, int]]:
    rank = func.row_number().over(order_by=Player.elo_rating.desc()).label("rank")

    stmt = (
        select(Player, rank)
        .join(event_player, event_player.c.player_id == Player.id)
        .where(event_player.c.event_id == event_id)
        .order_by(Player.elo_rating.desc())
        .limit(limit)
        .offset(offset)
    )
    return db.execute(stmt).all()


def get_event_player(db: SessionDep, *, event_id: uuid.UUID, player_id: uuid.UUID) -> Player | None:
    stmt = (
        select(Player)
        .join(event_player, event_player.c.player_id == Player.id)
        .where(Player.id == player_id and event_player.c.event_id == event_id)
    )
    return db.scalars(stmt).first()

import uuid

from sqlalchemy import ScalarResult, func, select

from app.api.dependencies import SessionDep
from app.domain.events.models import Event, event_player
from app.domain.players.models import Player


class EventRepository:
    def __init__(self, session: SessionDep):
        self.session = session

    def add(self, event: Event) -> None:
        self.session.add(event)

    def get(self, id: uuid.UUID) -> Event:
        stmt = select(Event).where(Event.id == id)
        return self.session.scalar(stmt)

    def get_players(self, id: uuid.UUID, limit: int, offset: int) -> ScalarResult[Player]:
        rank = func.row_number().over(order_by=Player.elo_rating.desc()).label("rank")

        stmt = (
            select(Player, rank)
            .join(event_player, event_player.c.player_id == Player.id)
            .where(event_player.c.event_id == id)
            .order_by(Player.elo_rating.desc())
            .limit(limit)
            .offset(offset)
        )
        return self.session.scalars(stmt)


def get_event_player(db: SessionDep, *, event_id: uuid.UUID, player_id: uuid.UUID) -> Player | None:
    stmt = (
        select(Player)
        .join(event_player, event_player.c.player_id == Player.id)
        .where(Player.id == player_id and event_player.c.event_id == event_id)
    )
    return db.scalars(stmt).first()

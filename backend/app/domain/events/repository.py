import uuid

from sqlalchemy import ScalarResult, distinct, func, select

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

    def fetch_player_ids(self, id: uuid.UUID, player_ids: list[uuid.UUID]):
        stmt = select(distinct(event_player.c.player_id)).where(
            event_player.c.event_id == id, event_player.c.player_id.in_(player_ids)
        )
        return self.session.scalars(stmt)

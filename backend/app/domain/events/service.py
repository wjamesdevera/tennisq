from uuid import UUID

from sqlalchemy.orm import Session

from app.core.errors import ResourceNotFoundError
from app.domain.events.models import Event
from app.domain.events.schemas import EventCreate
from app.domain.players.models import Player

from .repository import EventRepository


class EventService:
    def __init__(self, session: Session):
        self.session = session
        self.repo = EventRepository(session)

    def create(self, data: EventCreate) -> Event:
        event = Event(**data.model_dump())

        self.repo.add(event)
        self.session.commit()
        self.session.refresh(event)

        return event

    def get(self, id: UUID) -> Event | None:
        event = self.repo.get(id)

        if not event:
            raise ResourceNotFoundError(message=f"Event:{str(id)} not found")

        return event

    def add_player(self, id: UUID, player: Player):
        event = self.get(id)
        event.players.append(player)

        self.session.commit()
        return event

    def get_players(self, id: UUID, limit: int = 10, offset: int = 0):
        players = self.repo.get_players(id, limit, offset)
        return players.all()

    def ensure_players_in_event(self, id: UUID, players: list[UUID]) -> None:
        existing_ids = self.repo.fetch_player_ids(id, players)
        missing_ids = set(players) - set(existing_ids)
        if len(missing_ids) != 0:
            raise ResourceNotFoundError(f"Player ids: {missing_ids} not found in Event: {id}")

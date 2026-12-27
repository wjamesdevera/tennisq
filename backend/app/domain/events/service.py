from uuid import UUID

from app.api.dependencies import SessionDep
from app.core.errors import ResourceNotFoundError
from app.domain.players.models import Player
from app.domain.players.schemas import PlayerPublic, PlayerPublicList
from app.domain.events.schemas import EventCreate
from app.domain.events.models import Event


from .repository import EventRepository, get_event as r_get_event
from .repository import get_event_players as r_get_event_players


class EventService():

    def __init__(self, session: SessionDep):
        self.session = session
        self.repo = EventRepository(session)

    def create(self, data=EventCreate) -> Event:
        event = Event(**data.model_dump())

        self.repo.add(event)
        self.session.commit()
        self.session.refresh(event)

        return event


def get_event(db: SessionDep, *, event_id: UUID):
    event = r_get_event(db, event_id=event_id)

    if not event:
        raise ResourceNotFoundError(message=f"Event:{str(event_id)} not found")

    return event


def get_event_players(
    db: SessionDep, *, event_id: UUID, limit: int = 10, offset: int = 0
) -> list[PlayerPublicList]:
    rows = r_get_event_players(db, event_id=event_id, limit=limit, offset=offset)
    return [
        PlayerPublicList(**PlayerPublic.model_validate(player).model_dump(), rank=rank)
        for player, rank in rows
    ]


def add_player_to_event(db: SessionDep, *, event_id: UUID, player: Player):
    event = get_event(db, event_id=event_id)
    event.players.append(player)
    db.commit()
    db.refresh(event)
    return event


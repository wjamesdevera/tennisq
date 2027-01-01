from uuid import UUID

from sqlalchemy.orm import Session

from app.core.errors import BusinessRuleViolationError, ResourceNotFoundError
from app.domain.events.models import Event
from app.domain.events.schemas import EventCreate
from app.domain.players.models import Player
from app.domain.players.schemas import PlayerPublic, PlayerPublicList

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

    def get_players(self, id: UUID, limit: int = 10, offset: int = 0) -> list[PlayerPublicList]:
        rows = self.repo.get_players(id, limit, offset)
        players = []
        for player, player_rank in rows:
            player.rank = player_rank  # temporary attribute, not saved to the database
            players.append(player)
        return players

    def ensure_players_in_event(self, id: UUID, players: list[UUID]) -> list[UUID]:
        existing_ids = self.repo.fetch_player_ids(id, players)
        missing_ids = set(players) - set(existing_ids)
        if len(missing_ids) != 0:
            raise ResourceNotFoundError(f"Player ids: {missing_ids} not found in Event: {id}")
        return existing_ids

    def get_candidate_player(self, id: UUID) -> list[PlayerPublic]:
        players = self.repo.find_match_up_candidates(id)
        if len(players) != 4:
            raise BusinessRuleViolationError("Not enough players")

        return [PlayerPublic.model_validate(p) for p in players]

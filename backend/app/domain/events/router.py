from typing import Annotated
import uuid

from fastapi import APIRouter, Depends, status

from app.api.dependencies import SessionDep
from app.domain.events.schemas import EventCreate, EventPublic
from app.domain.players.repository import create_player
from app.domain.players.schemas import PlayerCreate

from .service import add_player_to_event, EventService
from .service import get_event as s_get_event
from .service import get_event_players as s_get_event_players

router = APIRouter()

def get_service(session: SessionDep) -> EventService:
    return EventService(session)


Service = Annotated[EventService, Depends(get_service)]


@router.post("", response_model=EventPublic, status_code=status.HTTP_201_CREATED)
def create_event(data: EventCreate, service: Service):
    return service.create(data)


@router.get("/{event_id}")
def get_event(db: SessionDep, event_id: uuid.UUID):
    event = s_get_event(db, event_id=event_id)
    return EventPublic.model_validate(event)


@router.get("/{event_id}/players")
def get_event_players(db: SessionDep, event_id: uuid.UUID, limit: int = 10, offset: int = 0):
    players = s_get_event_players(db, event_id=event_id, limit=limit, offset=offset)
    return players


@router.post("/{event_id}/players")
def post_event_player(db: SessionDep, event_id: uuid.UUID, player_in: PlayerCreate):
    new_player = create_player(db, player_name=player_in.name)
    add_player_to_event(db, event_id=event_id, player=new_player)
    return new_player

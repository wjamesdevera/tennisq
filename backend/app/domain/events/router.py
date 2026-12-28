import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.api.dependencies import SessionDep
from app.domain.events.schemas import EventCreate, EventPublic
from app.domain.events.service import EventService

router = APIRouter(prefix="/events", tags=["Events"])


def get_service(session: SessionDep) -> EventService:
    return EventService(session)


ServiceDep = Annotated[EventService, Depends(get_service)]


@router.post("", response_model=EventPublic, status_code=status.HTTP_201_CREATED)
def create_event(data: EventCreate, service: ServiceDep):
    return service.create(data)


@router.get("/{event_id}", response_model=EventPublic)
def get_event(event_id: uuid.UUID, service: ServiceDep):
    return service.get(event_id)


# @router.post("/{event_id}/players")
# def post_event_player(db: SessionDep, event_id: uuid.UUID, player_in: PlayerCreate):
#     new_player = create_player(db, player_name=player_in.name)
#     add_player_to_event(db, event_id=event_id, player=new_player)
#     return new_player

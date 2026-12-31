from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import SessionDep
from app.domain.events.router import ServiceDep as EventServiceDep
from app.domain.players.schemas import PlayerCreate, PlayerPublic, PlayerPublicList
from app.domain.players.service import PlayerService

router = APIRouter(prefix="/events/{event_id}/players", tags=["Players"])


def get_service(session: SessionDep):
    return PlayerService(session)


PlayerServiceDep = Annotated[PlayerService, Depends(get_service)]


@router.post("", response_model=PlayerPublic)
def add_player_to_event(
    event_id: UUID, data: PlayerCreate, p_service: PlayerServiceDep, e_service: EventServiceDep
):
    e_service.get(event_id)
    player = p_service.create(data)
    e_service.add_player(event_id, player)
    return player


@router.get("", response_model=list[PlayerPublicList])
def get(event_id: UUID, event_service: EventServiceDep, limit: int, offset: int):
    players = event_service.get_players(event_id, limit, offset)
    return players

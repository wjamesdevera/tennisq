from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends

from app.api.dependencies import SessionDep
from app.domain.match.schemas import MatchIn
from app.domain.match.service import MatchService

router = APIRouter(prefix="/events/{event_id}/matches", tags=["Matches"])


def get_service(session: SessionDep) -> MatchService:
    return MatchService(session)


MatchServiceDep = Annotated[MatchService, Depends(get_service)]


# POST /events/{event_id}/matches
@router.post("")
def create_match(event_id: UUID, data: MatchIn, match_service: MatchServiceDep):
    match = match_service.create(event_id, data)
    return {"event_id": event_id, "match": match}


# TODO: Insert a new match

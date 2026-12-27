from uuid import UUID

from fastapi import APIRouter

from app.api.dependencies import SessionDep
from app.domain.match.schemas import MatchIn

router = APIRouter()


@router.post("")
def get_all_matches(event_id: UUID, session: SessionDep, match_in: MatchIn):
    # get all
    return {"event_id": event_id}


#
#
#


# TODO: Insert a new match

from fastapi import APIRouter

from app.domain.events.router import router as event_router
from app.domain.match.router import router as match_router

api_router = APIRouter()

api_router.include_router(event_router, prefix="/events", tags=["Events"])
api_router.include_router(match_router, prefix="/events/{event_id}/matches", tags=["Matches"])

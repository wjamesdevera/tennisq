from fastapi import APIRouter

from app.domain.events.router import router as event_router
from app.domain.match.router import router as match_router
from app.domain.players.router import router as player_router

api_router = APIRouter()

api_router.include_router(player_router)
api_router.include_router(event_router)
api_router.include_router(match_router)

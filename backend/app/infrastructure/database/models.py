# Import all models so SQLAlchemy registers them.

from app.domain.events.models import Event
from app.domain.players.models import Player

__all__ = ["Event", "Player"]

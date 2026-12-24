# Import all models so SQLAlchemy registers them.

from app.domain.events.models import Event
from app.domain.match.models import Match, Set, Team
from app.domain.players.models import Player

__all__ = ["Event", "Player", "Match", "Set", "Team"]

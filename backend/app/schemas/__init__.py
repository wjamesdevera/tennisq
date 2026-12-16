from .event import Event
from .match_log import MatchLog, Set
from .player import Player
from .team import Team

_schema_namespace = {
    "Player": Player,
    "Event": Event,
    "MatchLog": MatchLog,
    "Set": Set,
    "Team": Team,
}

Player.model_rebuild(_types_namespace=_schema_namespace)
Event.model_rebuild(_types_namespace=_schema_namespace)
MatchLog.model_rebuild(_types_namespace=_schema_namespace)
Set.model_rebuild(_types_namespace=_schema_namespace)
Team.model_rebuild(_types_namespace=_schema_namespace)

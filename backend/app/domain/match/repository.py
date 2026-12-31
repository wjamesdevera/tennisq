from uuid import UUID

from sqlalchemy import insert
from sqlalchemy.orm import Session

from app.domain.match.models import Match, Team, team_player


class MatchRepository:
    def __init__(self, session: Session):
        self.session = session

    def add(self, match: Match):
        return self.session.add(match)


class TeamRepository:
    def __init__(self, session: Session):
        self.session = session

    def add(self, team: Team) -> Team:
        self.session.add(team)
        self.session.flush()  # assigns team.id, no commit yet
        return team

    def add_player(self, team: Team, player_id: UUID) -> int:
        if not player_id:
            return 0

        self.session.execute(
            insert(team_player),
            [{"team_id": team.id, "player_id": player_id}],
        )
        return 1

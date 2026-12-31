from uuid import UUID

from sqlalchemy.orm import Session

from app.core.errors import RequesetValidationError
from app.domain.events.service import EventService
from app.domain.match.models import Match, Team
from app.domain.match.repository import MatchRepository, TeamRepository
from app.domain.match.schemas import MatchIn


class MatchService:
    def __init__(self, session: Session):
        self.session = session
        self.repo = MatchRepository(session)
        self.team_service = TeamService(session)

    def create(self, event_id: UUID, data: MatchIn):

        # validate event

        # databased call
        self._validate_event(event_id)

        # database call
        player_ids = data.team_a + data.team_b
        self._validate_players(event_id=event_id, player_ids=player_ids)

        match = Match(
            event_id=event_id,
        )

        try:
            self.repo.add(match)
            self.session.flush()
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        team_a = self.team_service.create(0, match_id=match.id)
        team_b = self.team_service.create(1, match_id=match.id)

        for pid in data.team_a:
            self.team_service.add_player(team_a, pid)
        for pid in data.team_b:
            self.team_service.add_player(team_b, pid)

        return match

    def generate_match_up(self, event_id: UUID):
        self._validate_event(event_id)

        event_service = EventService(self.session)
        players = event_service.get_candidate_player(event_id)

        team_a = []
        team_b = []

        # move them to two teams
        for i, p in enumerate(players):
            if i % 2 == 0:
                team_a.append(p)
            else:
                team_b.append(p)

        return {
            "team_a": team_a,
            "team_b": team_b
        }


    def _validate_event(self, event_id: UUID) -> None:
        event_service = EventService(self.session)
        event_service.get(event_id)

    def _validate_players(self, *, event_id: UUID, player_ids: list[UUID]) -> None:
        event_service = EventService(self.session)
        if len(set(player_ids)) != 4:
            raise RequesetValidationError()
        event_service.ensure_players_in_event(event_id, player_ids)




class TeamService:

    def __init__(self, session: Session):
        self.session = session
        self.repo = TeamRepository(session)

    def create(self, side: int, match_id: UUID) -> Team:
        team = Team(team_side=side, match_id=match_id)
        try:
            self.repo.add(team)
            self.session.flush()
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return team

    def add_player(self, team: Team, player_id: list[UUID]) -> Team:
        try:
            self.repo.add_player(team, player_id)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return team

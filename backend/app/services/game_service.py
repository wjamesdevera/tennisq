from app.schemas.match_log import MatchCategory
from app.schemas.player import PlayerSex
import math


def compute_tennis_elo(
    r_a: float,
    r_b: float,
    games_a: int,
    games_b: int,
    k_base: float = 32.0
) -> tuple[float, float]:
    # Step 1: Calculate expected win probability (standard Elo)
    e_a = 1 / (1 + 10 ** ((r_b - r_a) / 400))

    # Step 2: Determine actual match outcome (1 for win, 0 for loss)
    s_a = 1.0 if games_a > games_b else 0.0

    # Step 3: Compute margin multiplier based on game dominance
    total_games = games_a + games_b
    game_margin = abs(games_a - games_b) / total_games
    margin_multiplier = 0.5 + game_margin

    # Step 4: Update ratings
    k_effective = k_base * margin_multiplier
    r_a_new = r_a + k_effective * (s_a - e_a)
    r_b_new = r_b + k_effective * ((1 - s_a) - (1 - e_a))

    return round(r_a_new, 1), round(r_b_new, 1)


def compute_doubles_elo(
    r_a1: float,
    r_a2: float,
    r_b1: float,
    r_b2: float,
    games_a: int,
    games_b: int,
    winner_a: bool,
    k_base: float = 32.0,
) -> tuple[float, float, float, float]:

    # 1. Calculate average team ratings
    team_a = (r_a1 + r_a2) / 2
    team_b = (r_b1 + r_b2) / 2

    # 2. Calculate expected win probability
    expected_a = 1 / (1 + 10 ** ((team_b - team_a) / 400))

    # 3. Actual match outcome
    actual_a = 1.0 if winner_a else 0.0

    # 4. Calculate margin of victory
    total_games = games_a + games_b

    if total_games <= 0 or min(games_a, games_b) < 0:
        raise ValueError("Invalid game scores")

    game_margin = abs(games_a - games_b) / total_games

    # Logarithmic margin multiplier
    margin_multiplier = 1 + 0.5 * math.log1p(game_margin)

    # 5. Calculate rating adjustment
    k_effective = k_base * margin_multiplier

    delta = k_effective * (actual_a - expected_a)

    # 6. Apply the same adjustment to each player
    # Winners gain; losers lose.
    r_a1_new = r_a1 + delta
    r_a2_new = r_a2 + delta

    r_b1_new = r_b1 - delta
    r_b2_new = r_b2 - delta

    return (
        round(r_a1_new, 1),
        round(r_a2_new, 1),
        round(r_b1_new, 1),
        round(r_b2_new, 1),
    )


category_sex_match_up = {
    PlayerSex.MALE: [MatchCategory.MENS_DOUBLES, MatchCategory.MENS_SINGLES],
    PlayerSex.FEMALE: [MatchCategory.WOMENS_DOUBLES,
                       MatchCategory.WOMENS_SINGLES]
}


def get_game_sex(category: MatchCategory) -> PlayerSex | None:
    for sex, categories in category_sex_match_up.items():
        if category in categories:
            return sex
    return None

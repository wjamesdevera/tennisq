from app.schemas.category import MatchCategory
from app.schemas.player import PlayerSex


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

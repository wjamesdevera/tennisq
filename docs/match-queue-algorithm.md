# Tennis-Q: Match Queue and Elo Rating Algorithm

**Audience**: Product owners, session organizers, and developers maintaining Tennis-Q

**Purpose**: Explain how Tennis-Q decides who plays next and how player ratings change after a match

**Status**: Draft v2

## 1. Overview

Tennis-Q keeps a fair, rotating line of players for a shared court session. It does two jobs:

1. Queueing: decide which players take the court next.
2. Rating: update each player's Elo rating after every match so future pairings reflect current skill.

**Glossary**

| Term           | Meaning                                                                                             |
| -------------- | --------------------------------------------------------------------------------------------------- |
| Match          | One complete contest between two players (singles) or two teams (doubles).                          |
| Matches Played | Number of completed matches a player has taken part in. Drives queue priority.                      |
| Games          | The tennis scoring units inside a match (for example, 6-4 means 10 games). Drive the rating margin. |
| Elo rating     | A numeric skill estimate. Higher means stronger.                                                    |
| Expected score | The probability, calculated from the rating gap, that a player wins.                                |

## 2. Queueing Algorithm

### 2.1 Inputs

| Input          | Source     | Notes                                      |
| -------------- | ---------- | ------------------------------------------ |
| Matches played | Per player | Resets after each event                    |
| Elo rating     | Per player | Every new player starts at 1200            |
| Active status  | Per player | Only players marked available are eligible |

### 2.2 Ordering Rules

The queue is ordered by two factors, applied in this order:

1. Fewest matches played first. Players who have played less are prioritized, so everyone gets similar court time.
2. Closest Elo rating. Among the players who qualify by rule 1, the match is made between players with the most similar ratings, so contests stay competitive.

### 2.3 Singles

The next match is made from the top 2 players in queue order, chosen for fewest matches played and closest Elo rating.

### 2.4 Doubles

The next match is made from the top 4 players, ranked by Elo rating within that group. Teams are formed to balance strength:

| Team   | Members                                  |
| ------ | ---------------------------------------- |
| Team 1 | Highest-rated (1st) + lowest-rated (4th) |
| Team 2 | 2nd-rated + 3rd-rated                    |

Pairing the strongest with the weakest keeps the combined team ratings close.

### 2.5 Edge Cases

| Case                                                                 | Current Behavior                     | Status                                                        |
| -------------------------------------------------------------------- | ------------------------------------ | ------------------------------------------------------------- |
| Fewer players than needed (under 2 for singles, under 4 for doubles) | Not defined                          | `[TODO]`                                                      |
| New player joins mid-session with 0 matches                          | Would jump to the front of the queue | `[TODO: Decide whether to start them at the session average]` |
| Same players matched repeatedly                                      | Not defined                          | `[TODO: Add a rematch-avoidance rule?]`                       |
| Several players with equal matches played and equal Elo              | Not Defined                          | `[TODO: Define tie-breaker]`                                  |
| Player leaves mid-queue                                              | Not defined                          | `[TODO]`                                                      |
| Multiple courts running at once                                      | Not defined                          | `[TODO]`                                                      |

## Elo Rating System

### 3.1 Parameters

| Parameter        | Value           | Meaning                                                                                 |
| ---------------- | --------------- | --------------------------------------------------------------------------------------- |
| Starting rating  | 1200            | Rating assigned to every new player                                                     |
| Based K-factor   | 32              | Maximum rating movement for a standard match. Higher values make ratings change faster. |
| Rating precision | 1 decimal place | Results are rounded after each match                                                    |

### 3.2 How a Rating Update Works

After a match, each player's rating is recalculated in four steps.

Step 1: Expected score.
The rating gap predicts each player's chance of winning. Equal ratings give 50% each. A gap of 400 points gives the stronger player about a 91% chance.

Step 2: Actual result.
The winner is the player with more games won. The winner scores 1 and the loser scores 0.

Step 3: Margin multiplier.
Winning big counts for more than winning narrowly.

- Margin = (games won by the winner minus games won by the loser) divided by total games played.
- Multiplier = 0.5 + margin.
- The multiplier ranges from 0.5 (a tie) to 1.5 (a shutout such as 6-0).

Step 4: Apply the change.

- Effective K = Base K × Multiplier (so between 16 and 48).
- Rating change = Effective K × (Actual result minus Expected score).
- The winner gains that amount and the loser loses the same amount. Total rating in the system stays constant.
  3.3 What This Means in Practice
- Upsets move ratings more. Beating a stronger player earns a larger gain than beating a weaker one, because the result was less expected.
- Dominant wins move ratings more. A 6-0 result changes ratings up to three times as much as a very close match.
- Expected wins move ratings less. A strong player beating a weak one gains little.

### 3.3 What This Means in Practice

- Upsets move ratings more. Beating a stronger player earns a larger gain than beating a weaker one, because the result was less expected.
- Dominant wins move ratings more. A 6-0 result changes ratings up to three times as much as a very close match.
- Expected wins move ratings less. A strong player beating a weak one gains little.

### 3.4 Worked Examples

| Scenario                            | Score      | Expected win chance (winner) | Margin multiplier | Effective K | Winner           | Loser            |
| ----------------------------------- | ---------- | ---------------------------- | ----------------- | ----------- | ---------------- | ---------------- |
| Equal players: A (1200) vs B (1200) | A wins 6-4 | 50%                          | 0.70              | 22.4        | A: 1200 → 1211.2 | B: 1200 → 1188.8 |
| Upset: A (1100) vs B (1300)         | A wins 6-3 | 24%                          | 0.83              | 26.7        | A: 1100 → 1120.3 | B: 1300 → 1279.7 |
| Favorite wins: A (1300) vs B (1100) | A wins 6-3 | 76%                          | 0.83              | 26.7        | A: 1300 → 1306.4 | B: 1100 → 1093.6 |

The second and third rows use the same score and the same players. The upset moves ratings about three times as far.

### 3.5 Edge Cases and Known Limitations

> Defect risk: The current logic treats any match where the games are equal as a loss for player A and a win for player B. A tied or abandoned match should not be scored this way.

## The Queueing Algorithm

Each player is given a starting 1200 elo rating, players are queued based on the number of matches they played. Players are sorted where the players with the least amount of games played are prioritize to play next. Another deciding factor would be the players strength. The top 2 players with least amount of games and elo rating close to each other are to be queued next to play. In case of doubles, the top 4 players where the 1st, 4th player are teamed with each other while the 2nd and 3rd are teamed with each other.

| Case                                | Current Behavior                                                  | Status                                                                                                       |
| ----------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Tied games (for example 5-5)        | Player B is credited with a win                                   | `[TODO: Define draw handling, e.g. score 0.5 each, or reject the result]`                                    |
| Zero games recorded (0-0)           | Margin calculation divides by zero                                | `[TODO: Reject input with a validation error]`                                                               |
| Doubles matches                     | The formula is defined for two individual players only            | `[TODO: Define team rating, e.g. average of both members, and whether each member receives the same change]` |
| Retirement or walkover              | Not defined                                                       | `[TODO]`                                                                                                     |
| Provisional ratings for new players | Every player uses K = 32 regardless of experience                 | `[TODO: Consider a higher K for a player's first N matches]`                                                 |
| Rating floor or ceiling             | None                                                              | `[TODO]`                                                                                                     |
| Short sets vs full matches          | Margin is a ratio, so a 4-2 score and 6-3 score count identically | Accepted behavior; document if intentional                                                                   |
| Disputed or corrected scores        | Not defined                                                       | `[TODO: Define whether ratings can be recalculated]`                                                         |

## 4. How the Two Systems Interact

1. Players start at 1200 with 0 matches played.
2. The queue selects the next match using matches played first, then Elo closeness.
3. After the match, both players' matches-played counts increase by 1 and their ratings update.
4. The next queue calculation uses the new values.

Because matches played drives priority, a strong player is not kept off court for winning. Elo only decides who is matched against whom, not who plays.

## 5. Open Items Summary

- [ ] Define how the two queue factors combine, plus the final tie-breaker.
- [ ] Decide whether matches played resets per session.
- [ ] Define draw, 0-0, and walkover handling.
- [ ] Define doubles rating updates.
- [ ] Define late-joiner and rematch rules.
- [ ] Decide on provisional K-factor and rating bounds.

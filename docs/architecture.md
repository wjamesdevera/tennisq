# Architecture

Version: v1

## Technology Stack

| Layer          | Technology  |
| -------------- | ----------- |
| Frontend       | NextJS      |
| Backend        | FastAPI     |
| Database       | PostgresSQL |
| Infrastructure | `TBD`       |

## System Overview

A 3 layer system architecture client layer (NextJS) handles the user interaction and communicates with the backend server (FastAPI) that handles database communicate and business logic computation.

## Architecture Diagram

![architecture-diagram](imgs/architecture-diagram.svg)

## Data Model

List the core entities and their relationships.

**Event**
| Field Name | Data Type | Field Length | Description |
| ---------- | --------- | ------------ | ----------- |
| `id` | uuid | N/A | primary key |
| `name` | VARCHAR | 150 | name of the event |
| `description` | TEXT | 200 | a short description of the event. `optional` |
| `status` | VARCHAR | 20 | a status of the event `on going`, `ended` |
| `date` | date | N/A | date the event will occur |

**Player**
| Field Name | Data Type | Field Length | Description |
| ---------- | --------- | ------------ | ----------- |
| `id` | uuid | N/A | primary key |
| `name` | VARCHAR | 150 | name of the player |
| `elo_rating` | INT | N/A | player's elo rating |
| `join_time` | datetime | N/A | time the player joined the event |
| `matches_won` | INT | N/A | number of matches won by player |
| `matches_lost` | INT | N/A | number of matches lost by player |

**Match**
| Field Name | Data Type | Field Length | Description |
| ---------- | --------- | ------------ | ----------- |
| `id` | uuid | N/A | primary key |
| `status` | VARCHAR | 20 | status of the match |
| `category` | VARCHAR | 50 | category of the match `singles`, `doubles`, `mixed` |

**Set**
| Field Name | Data Type | Field Length | Description |
| ---------- | --------- | ------------ | ----------- |
| `id` | INTEGER | N/A | primary key |
| `set_number` | INTEGER | N/A | order of which set in a match |
| `team_1_score` | INTEGER | N/A | result team 1 score in the set |
| `team_2_score` | INTEGER | N/A | result team 2 score in the set |

**Team**
| Field Name | Data Type | Field Length | Description |
| ---------- | --------- | ------------ | ----------- |
| `id` | uuid | N/A | unified unique id |
| `team_side` | INTEGER | N/A | side of which the team is playing |

### Entity Relationship Diagram

![Linkt to Entity Relationship Diagram](imgs/erd.svg)

## API Design

List the important endpoints or operations.

**Event**

- POST `/v1/events/` - create an event
- GET `/v1/events/{event_id}/` - get an event

**Players**

- POST `/v1/events/{event_id}/players
- PATCH `/v1/events/{event_id}/players/{player_id}
- DELETE `/v1/events/{event_id}/players/{player_id}

**Match**

- POST `/v1/events/{event_id}/matches - record match result
- DELETE `v1/events/{event_id}/matches - delete a match result

**Match Making**

- GET `/v1/events/{event_id}/matchmaking - get a match-up

## Authentication & Authorization

N/A

## Key Technical Considerations

- Error handling:
- Validation:
- Logging:
- Security:
- Deployment:

## Out of Scope

Technical concerns intentionally postponed.

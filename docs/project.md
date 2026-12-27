# DeuceOS

## Overview

DeuceOS is a web application designed to help tennis event organizers manage participants, record match results, and generate balanced singles and doubles matchups using players' Elo ratings.

The application aims to simplify the organization of casual tennis events by providing a centralized place to manage participants, track match results, and organize matchups.

## Vision

The long-term vision for DeuceOS is to become a practical tool for organizing and managing casual tennis events, while helping players track their performance over time.

Future versions may expand to include persistent player profiles and ratings, cross-event match history, player statistics, event scheduling, and multi-court management.

These are potential future capabilities, not commitments for the current MVP.

## Problem

Tennis event organizers often struggle to manage participants, keep track of match results, and create balanced matchups based on players' skill levels.

Without a centralized system, organizers may need to rely on manual record-keeping and their own judgment when deciding which players should compete against each other.

DeuceOS aims to address these challenges by simplifying participant management, match recording, and Elo-based matchmaking.

## Target Users

**Primary:**

- **Tennis Event Organizers:** Individuals who organize casual tennis open plays, tournaments, and other tennis events. They need a convenient way to manage participants, record match results, and generate balanced matchups.

**Secondary:**

- **Casual Tennis Players:** Players who participate in organized events and benefit from balanced matchups and accessible match history.

## Goals

- Provide a simple interface for creating and managing tennis events and their participants.
- Allow organizers to record match results and maintain match history within an event.
- Generate balanced singles and doubles matchups using participating players' Elo ratings.
- Make organizing casual tennis events easier and less dependent on manual record-keeping.

## Non-Goals

The following are explicitly outside the scope of the MVP:

- User accounts and authentication.
- Multi-court match management.
- Persistent player profiles and Elo ratings across different events.

## MVP Features

- [ ] **Event Management:** Users can create, manage, and end tennis events.
- [ ] **Event Player Management:** Users can add and remove participants from an event.
- [ ] **Event Match Recording:** Users can record match results and maintain match history within an event.
- [ ] **Matchmaking:** The system can generate balanced singles and doubles matchups based on participating players' Elo ratings.

## Success Criteria

The project is considered successful when the following criteria are met:

**Event Management**

- [ ] A user can create an event.
- [ ] A user can manage and end an event.
- [ ] Recently accessed event IDs are stored in the browser's `localStorage` so users can retrieve those events later.

**Player Management**

- [ ] A user can add participants to an event.
- [ ] A user can remove participants from an event.
- [ ] Newly added participants receive a default Elo rating.

**Match Recording and Matchmaking**

- [ ] A user can record match results.
- [ ] The system updates participating players' Elo ratings after a match is recorded.
- [ ] The system can generate balanced singles and doubles matchups based on players' Elo ratings.
- [ ] Recorded match results and rating updates are reflected in the event's match history.

**Deployment**

- [ ] The application is deployed and accessible.
- [ ] The core MVP features are usable in the deployed application.

## Constraints

- **Start Date:** December 26, 2026
- **End Date:** January 10, 2027
- **Budget:** N/A
- **Technology:** Next.js, FastAPI, PostgreSQL
- **Hosting:** To be determined

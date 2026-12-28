export interface Player {
  id: number;
  name: string;
  matchesWon: number;
  matchesLost: number;
  matchesPlayed: number;
  createdAt: string;
  updatedAt: string;
}

export interface GetPlayersResponse {
  players: Player[];
}

export interface PlayerTableRow {
  id: number;
  name: string;
  matchesWon: number;
  matchesLost: number;
  matchesPlayed: number;
}

export interface CreatePlayer {
  name: string;
}

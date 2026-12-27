export interface Player {
  id: number;
  name: string;
  rank: number;
  gamesWon: number;
  gamesLost: number;
  setsWon: number;
  setsLost: number;
  matchesPlayed: number;
  createdAt: string;
  updatedAt: string;
}

export interface GetPlayersResponse {
  status: string;
  data: {
    total: number;
    limit: number;
    offset: number;
    players: Player[];
  };
}

export interface PlayerTableRow {
  id: number;
  name: string;
  rank: number;
  gamesWon: number;
  gamesLost: number;
  setsWon: number;
  setsLost: number;
  matchesPlayed: number;
}

export interface CreatePlayer {
  name: string;
}

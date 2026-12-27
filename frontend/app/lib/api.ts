import type {
  CreateEvent,
  Event,
} from "@/app/schemas/event";
import type {
  CreatePlayer,
  GetPlayersResponse,
  Player,
} from "@/app/schemas/player";

export async function getPlayers(eventId: string): Promise<GetPlayersResponse> {
  const res = await fetch(
    `${process.env.BACKEND_API_URL}/v1/events/${eventId}/players?limit=100&offset=0`,
    { method: "GET" },
  );
  if (!res.ok) {
    throw new Error("Failed to fetch players");
  }
  return res.json();
}

export async function getEvent(
  eventId: string,
): Promise<{ status: string; data: Event }> {
  const res = await fetch(
    `${process.env.BACKEND_API_URL}/v1/events/${eventId}`,
    {
      method: "GET",
    },
  );
  if (!res.ok) {
    throw new Error("Failed to fetch events");
  }
  return res.json();
}

export async function createEvent(data: CreateEvent): Promise<Event> {
  const res = await fetch("/api/events", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });
  if (!res.ok) {
    console.log("Failed to create event", res.status, await res.text());
    throw new Error("Failed to create event");
  }
  return res.json();
}

export async function addPlayerToEvent(
  eventId: string,
  playerData: CreatePlayer,
): Promise<{ status: string; data: Player }> {
  const res = await fetch(`/api/events/${eventId}/players`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(playerData),
  });
  if (!res.ok) {
    throw new Error("Failed to add player to event");
  }
  return res.json();
}

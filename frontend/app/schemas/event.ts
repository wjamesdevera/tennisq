export interface CreateEvent {
  name: string;
  description?: string;
  date: string;
}

export interface Event {
  id: string;
  name: string;
  description?: string;
  date: string;
  createdAt: string;
  updatedAt: string;
}

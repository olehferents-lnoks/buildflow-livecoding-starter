import type { Paginated, Task } from "./types";

export interface TaskFilters {
  status?: string;
  project?: number;
}

export async function fetchTasks(filters: TaskFilters = {}): Promise<Task[]> {
  const params = new URLSearchParams();
  if (filters.status) params.set("status", filters.status);
  if (filters.project) params.set("project", String(filters.project));

  const res = await fetch(`/api/tasks/?${params.toString()}`);
  if (!res.ok) {
    throw new Error(`Failed to load tasks: ${res.status}`);
  }
  const data: Paginated<Task> = await res.json();
  return data.results;
}

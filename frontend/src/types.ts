export type TaskStatus = "todo" | "in_progress" | "blocked" | "done";

export interface Task {
  id: number;
  project: number;
  title: string;
  assignee: string;
  status: TaskStatus;
  due_date: string | null;
  days_until_due: number | null;
  created_at: string;
}

export interface Paginated<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

import { useEffect, useState } from "react";
import { Select, Space, Table, Tag, Typography } from "antd";
import type { ColumnsType } from "antd/es/table";
import { fetchTasks, type TaskFilters } from "../api";
import type { Task, TaskStatus } from "../types";

const STATUS_LABELS: Record<TaskStatus, string> = {
  todo: "To Do",
  in_progress: "In Progress",
  blocked: "Blocked",
  done: "Done",
};

const columns: ColumnsType<Task> = [
  { title: "Title", dataIndex: "title", key: "title" },
  { title: "Assignee", dataIndex: "assignee", key: "assignee" },
  {
    title: "Status",
    dataIndex: "status",
    key: "status",
    render: (status: TaskStatus) => <Tag>{STATUS_LABELS[status]}</Tag>,
  },
  {
    title: "Due date",
    dataIndex: "due_date",
    key: "due_date",
    render: (due: string | null) => due ?? "—",
  },
];

export default function TaskList() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(false);
  const [filters, setFilters] = useState<TaskFilters>({});

  useEffect(() => {
    setLoading(true);
    fetchTasks(filters)
      .then(setTasks)
      .finally(() => setLoading(false));
  }, [filters]);

  return (
    <Space direction="vertical" size="middle" style={{ width: "100%" }}>
      <Space>
        <Typography.Text>Status:</Typography.Text>
        <Select
          allowClear
          placeholder="All statuses"
          style={{ width: 180 }}
          value={filters.status}
          onChange={(status) => setFilters((prev) => ({ ...prev, status }))}
          options={Object.entries(STATUS_LABELS).map(([value, label]) => ({
            value,
            label,
          }))}
        />
      </Space>
      <Table
        rowKey="id"
        loading={loading}
        columns={columns}
        dataSource={tasks}
        pagination={false}
      />
    </Space>
  );
}

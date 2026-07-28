export type TaskStatus = 'TODO' | 'IN_PROGRESS' | 'IN_REVIEW' | 'DONE' | 'BLOCKED' | 'CANCELLED';
export type TaskPriority = 'LOW' | 'MEDIUM' | 'HIGH' | 'URGENT';

export interface User {
  id: number;
  email: string;
  full_name: string;
  job_title?: string;
  avatar_url?: string;
  department_id?: number;
  team_id?: number;
  manager_id?: number;
  is_active: boolean;
  is_superuser: boolean;
  roles: { id: number; name: string }[];
  created_at: string;
  updated_at: string;
}

export interface TaskLabel {
  id: number;
  name: string;
  color_code: string;
}

export interface Subtask {
  id: number;
  task_id: number;
  title: string;
  is_completed: boolean;
}

export interface ChecklistItem {
  id: number;
  task_id: number;
  content: string;
  is_checked: boolean;
}

export interface TaskComment {
  id: number;
  task_id: number;
  user_id: number;
  content: string;
  author?: User;
  created_at: string;
}

export interface TaskAttachment {
  id: number;
  file_name: string;
  file_url: string;
  file_type?: string;
  file_size_bytes: number;
  created_at: string;
}

export interface Task {
  id: number;
  title: string;
  description?: string;
  status: TaskStatus;
  priority: TaskPriority;
  start_date?: string;
  due_date?: string;
  completed_at?: string;
  estimated_hours: number;
  actual_hours: number;
  progress_percentage: number;
  is_recurring: boolean;
  is_archived: boolean;
  assignee_id?: number;
  creator_id: number;
  department_id?: number;
  assignee?: User;
  creator?: User;
  labels: TaskLabel[];
  subtasks: Subtask[];
  checklists: ChecklistItem[];
  comments: TaskComment[];
  attachments: TaskAttachment[];
  created_at: string;
  updated_at: string;
}

export interface Department {
  id: number;
  name: string;
  code: string;
  description?: string;
  head_id?: number;
  member_count: number;
  created_at: string;
}

export interface Team {
  id: number;
  name: string;
  description?: string;
  department_id: number;
  lead_id?: number;
  member_count: number;
  created_at: string;
}

export interface DashboardStats {
  total_tasks: number;
  completed_tasks: number;
  in_progress_tasks: number;
  overdue_tasks: number;
  completion_rate: number;
  total_employees: number;
  status_distribution: { status: string; count: number }[];
  priority_distribution: { priority: string; count: number }[];
  recent_trend: { date: string; created: number; completed: number; overdue: number }[];
  team_workload: { employee_id: number; employee_name: string; assigned_tasks_count: number; completed_tasks_count: number; workload_percentage: number }[];
  department_productivity: { department_id: number; department_name: string; total_tasks: number; completed_tasks: number; completion_rate: number }[];
}

export interface NotificationItem {
  id: number;
  title: string;
  message: string;
  notification_type: string;
  link?: string;
  is_read: boolean;
  created_at: string;
}

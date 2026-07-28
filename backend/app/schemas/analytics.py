from typing import List, Dict, Any
from pydantic import BaseModel

class StatusCount(BaseModel):
    status: str
    count: int

class PriorityCount(BaseModel):
    priority: str
    count: int

class TrendPoint(BaseModel):
    date: str
    created: int
    completed: int
    overdue: int

class WorkloadItem(BaseModel):
    employee_id: int
    employee_name: str
    assigned_tasks_count: int
    completed_tasks_count: int
    workload_percentage: float

class TeamProductivityItem(BaseModel):
    department_id: int
    department_name: str
    total_tasks: int
    completed_tasks: int
    completion_rate: float

class DashboardStatsResponse(BaseModel):
    total_tasks: int
    completed_tasks: int
    in_progress_tasks: int
    overdue_tasks: int
    completion_rate: float
    total_employees: int
    status_distribution: List[StatusCount]
    priority_distribution: List[PriorityCount]
    recent_trend: List[TrendPoint]
    team_workload: List[WorkloadItem]
    department_productivity: List[TeamProductivityItem]

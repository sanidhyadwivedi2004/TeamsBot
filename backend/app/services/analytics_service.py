from typing import List
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.repositories.task_repository import TaskRepository
from app.repositories.user_repository import UserRepository
from app.models.task import Task, TaskStatus
from app.models.user import User
from app.models.organization import Department
from app.schemas.analytics import DashboardStatsResponse, TrendPoint, TeamProductivityItem

class AnalyticsService:
    def __init__(self):
        self.task_repo = TaskRepository()
        self.user_repo = UserRepository()

    def get_dashboard_analytics(self, db: Session) -> DashboardStatsResponse:
        basic_stats = self.task_repo.get_dashboard_stats(db)
        total_employees = self.user_repo.count(db)

        # Build 7-day trend
        today = datetime.now(timezone.utc).date()
        trend_points = []
        for i in range(6, -1, -1):
            day = today - timedelta(days=i)
            day_start = datetime.combine(day, datetime.min.time()).replace(tzinfo=timezone.utc)
            day_end = datetime.combine(day, datetime.max.time()).replace(tzinfo=timezone.utc)

            created_cnt = db.query(func.count(Task.id)).filter(
                Task.created_at >= day_start, Task.created_at <= day_end, Task.is_deleted == False
            ).scalar() or 0

            completed_cnt = db.query(func.count(Task.id)).filter(
                Task.completed_at >= day_start, Task.completed_at <= day_end, Task.is_deleted == False
            ).scalar() or 0

            overdue_cnt = db.query(func.count(Task.id)).filter(
                Task.due_date < day_end, Task.status != TaskStatus.DONE, Task.is_deleted == False
            ).scalar() or 0

            trend_points.append(TrendPoint(
                date=day.strftime("%b %d"),
                created=created_cnt,
                completed=completed_cnt,
                overdue=overdue_cnt
            ))

        # Department Productivity
        departments = db.query(Department).filter(Department.is_deleted == False).all()
        dept_prod = []
        for dept in departments:
            t_total = db.query(func.count(Task.id)).filter(
                Task.department_id == dept.id, Task.is_deleted == False
            ).scalar() or 0

            t_done = db.query(func.count(Task.id)).filter(
                Task.department_id == dept.id, Task.status == TaskStatus.DONE, Task.is_deleted == False
            ).scalar() or 0

            rate = round((t_done / t_total * 100), 1) if t_total > 0 else 0.0
            dept_prod.append(TeamProductivityItem(
                department_id=dept.id,
                department_name=dept.name,
                total_tasks=t_total,
                completed_tasks=t_done,
                completion_rate=rate
            ))

        workload = self.user_repo.get_employee_workload(db)

        return DashboardStatsResponse(
            total_tasks=basic_stats["total_tasks"],
            completed_tasks=basic_stats["completed_tasks"],
            in_progress_tasks=basic_stats["in_progress_tasks"],
            overdue_tasks=basic_stats["overdue_tasks"],
            completion_rate=basic_stats["completion_rate"],
            total_employees=total_employees,
            status_distribution=basic_stats["status_distribution"],
            priority_distribution=basic_stats["priority_distribution"],
            recent_trend=trend_points,
            team_workload=workload,
            department_productivity=dept_prod
        )

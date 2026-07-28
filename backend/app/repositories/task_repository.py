from typing import List, Optional, Tuple
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, func, desc, asc
from app.repositories.base import BaseRepository
from app.models.task import Task, TaskStatus, TaskPriority, TaskLabel, Subtask, ChecklistItem, TaskComment, TimeEntry

class TaskRepository(BaseRepository[Task]):
    def __init__(self):
        super().__init__(Task)

    def filter_tasks(
        self,
        db: Session,
        search: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        assignee_id: Optional[int] = None,
        department_id: Optional[int] = None,
        is_archived: bool = False,
        skip: int = 0,
        limit: int = 10,
        sort_by: str = "id",
        sort_order: str = "desc"
    ) -> Tuple[List[Task], int]:
        query = db.query(Task).filter(Task.is_deleted == False, Task.is_archived == is_archived)

        if search:
            term = f"%{search}%"
            query = query.filter(or_(Task.title.ilike(term), Task.description.ilike(term)))

        if status:
            query = query.filter(Task.status == status)

        if priority:
            query = query.filter(Task.priority == priority)

        if assignee_id:
            query = query.filter(Task.assignee_id == assignee_id)

        if department_id:
            query = query.filter(Task.department_id == department_id)

        total = query.count()

        sort_attr = getattr(Task, sort_by, Task.id)
        if sort_order.lower() == "desc":
            query = query.order_by(desc(sort_attr))
        else:
            query = query.order_by(asc(sort_attr))

        items = query.offset(skip).limit(limit).all()
        return items, total

    def get_dashboard_stats(self, db: Session) -> dict:
        total_tasks = db.query(func.count(Task.id)).filter(Task.is_deleted == False).scalar() or 0
        completed_tasks = db.query(func.count(Task.id)).filter(
            Task.is_deleted == False, Task.status == TaskStatus.DONE
        ).scalar() or 0
        in_progress_tasks = db.query(func.count(Task.id)).filter(
            Task.is_deleted == False, Task.status == TaskStatus.IN_PROGRESS
        ).scalar() or 0

        now = datetime.now(timezone.utc)
        overdue_tasks = db.query(func.count(Task.id)).filter(
            Task.is_deleted == False,
            Task.status != TaskStatus.DONE,
            Task.due_date < now
        ).scalar() or 0

        completion_rate = round((completed_tasks / total_tasks * 100), 1) if total_tasks > 0 else 0.0

        # Status distribution
        status_counts = db.query(Task.status, func.count(Task.id)).filter(
            Task.is_deleted == False
        ).group_by(Task.status).all()
        status_dist = [{"status": str(s[0].value if hasattr(s[0], 'value') else s[0]), "count": s[1]} for s in status_counts]

        # Priority distribution
        priority_counts = db.query(Task.priority, func.count(Task.id)).filter(
            Task.is_deleted == False
        ).group_by(Task.priority).all()
        priority_dist = [{"priority": str(p[0].value if hasattr(p[0], 'value') else p[0]), "count": p[1]} for p in priority_counts]

        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "in_progress_tasks": in_progress_tasks,
            "overdue_tasks": overdue_tasks,
            "completion_rate": completion_rate,
            "status_distribution": status_dist,
            "priority_distribution": priority_dist,
        }

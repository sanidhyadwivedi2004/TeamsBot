from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from app.repositories.base import BaseRepository
from app.models.user import User, Role
from app.models.task import Task, TaskStatus

class UserRepository(BaseRepository[User]):
    def __init__(self):
        super().__init__(User)

    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email, User.is_deleted == False).first()

    def search_users(self, db: Session, query_str: str, skip: int = 0, limit: int = 10) -> List[User]:
        term = f"%{query_str}%"
        return (
            db.query(User)
            .filter(
                User.is_deleted == False,
                or_(
                    User.full_name.ilike(term),
                    User.email.ilike(term),
                    User.job_title.ilike(term)
                )
            )
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_employee_workload(self, db: Session) -> list:
        users = db.query(User).filter(User.is_deleted == False, User.is_active == True).all()
        result = []
        for user in users:
            total_assigned = db.query(func.count(Task.id)).filter(
                Task.assignee_id == user.id, Task.is_deleted == False, Task.is_archived == False
            ).scalar() or 0
            
            completed = db.query(func.count(Task.id)).filter(
                Task.assignee_id == user.id, Task.status == TaskStatus.DONE, Task.is_deleted == False
            ).scalar() or 0
            
            # Simple workload ratio logic based on active pending tasks
            active_pending = total_assigned - completed
            workload_pct = min(100.0, round((active_pending / 5.0) * 100, 1)) if active_pending > 0 else 0.0

            result.append({
                "employee_id": user.id,
                "employee_name": user.full_name,
                "assigned_tasks_count": total_assigned,
                "completed_tasks_count": completed,
                "workload_percentage": workload_pct
            })
        return result

class RoleRepository(BaseRepository[Role]):
    def __init__(self):
        super().__init__(Role)

    def get_by_name(self, db: Session, name: str) -> Optional[Role]:
        return db.query(Role).filter(Role.name == name).first()

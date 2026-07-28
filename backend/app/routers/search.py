from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.responses import success_response, APIResponse
from app.models.task import Task, TaskComment, TaskLabel
from app.models.user import User
from app.models.organization import Department

router = APIRouter(prefix="/search", tags=["Global Multi-Resource Search"])

@router.get("", response_model=APIResponse[dict])
def global_search(
    q: str = Query(..., min_length=2),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    term = f"%{q}%"

    # Tasks
    tasks = db.query(Task).filter(
        Task.is_deleted == False,
        or_(Task.title.ilike(term), Task.description.ilike(term))
    ).limit(5).all()

    # Users
    users = db.query(User).filter(
        User.is_deleted == False,
        or_(User.full_name.ilike(term), User.email.ilike(term), User.job_title.ilike(term))
    ).limit(5).all()

    # Departments
    departments = db.query(Department).filter(
        Department.is_deleted == False,
        or_(Department.name.ilike(term), Department.code.ilike(term))
    ).limit(5).all()

    # Comments
    comments = db.query(TaskComment).filter(
        TaskComment.content.ilike(term)
    ).limit(5).all()

    return success_response(data={
        "tasks": [{"id": t.id, "title": t.title, "status": t.status} for t in tasks],
        "employees": [{"id": u.id, "name": u.full_name, "email": u.email, "title": u.job_title} for u in users],
        "departments": [{"id": d.id, "name": d.name, "code": d.code} for d in departments],
        "comments": [{"id": c.id, "task_id": c.task_id, "snippet": c.content[:60]} for c in comments]
    }, message="Search completed")

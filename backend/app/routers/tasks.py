from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.responses import success_response, APIResponse, PaginatedResponse, MetaData
from app.schemas.task import (
    TaskCreate, TaskUpdate, TaskResponse, SubtaskCreate, TaskCommentCreate, TimeEntryCreate
)
from app.services.task_service import TaskService
from app.models.user import User

router = APIRouter(prefix="/tasks", tags=["Task Management"])
task_service = TaskService()

@router.get("", response_model=APIResponse[PaginatedResponse[TaskResponse]])
def list_and_filter_tasks(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = None,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    assignee_id: Optional[int] = None,
    department_id: Optional[int] = None,
    is_archived: bool = False,
    sort_by: str = "id",
    sort_order: str = "desc",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    skip = (page - 1) * page_size
    items, total = task_service.task_repo.filter_tasks(
        db=db,
        search=search,
        status=status,
        priority=priority,
        assignee_id=assignee_id,
        department_id=department_id,
        is_archived=is_archived,
        skip=skip,
        limit=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )

    task_responses = [TaskResponse.model_validate(t) for t in items]
    total_pages = (total + page_size - 1) // page_size if total > 0 else 1

    paginated_data = PaginatedResponse(
        items=task_responses,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(
        data=paginated_data,
        message="Tasks retrieved successfully",
        meta=MetaData(page=page, page_size=page_size, total_items=total, total_pages=total_pages)
    )

@router.post("", response_model=APIResponse[TaskResponse], status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = task_service.create_task(db, task_in, creator_id=current_user.id)
    return success_response(data=task, message="Task created successfully")

@router.get("/{task_id}", response_model=APIResponse[TaskResponse])
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = task_service.get_task_by_id(db, task_id)
    return success_response(data=task, message="Task details fetched")

@router.put("/{task_id}", response_model=APIResponse[TaskResponse])
def update_task(
    task_id: int,
    task_in: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    updated = task_service.update_task(db, task_id, task_in, user_id=current_user.id)
    return success_response(data=updated, message="Task updated successfully")

@router.delete("/{task_id}", response_model=APIResponse[dict])
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    success = task_service.task_repo.soft_delete(db, id=task_id, user_id=current_user.id)
    return success_response(data={"deleted": success}, message="Task deleted successfully")

@router.post("/{task_id}/subtasks", response_model=APIResponse[dict])
def add_subtask(
    task_id: int,
    subtask_in: SubtaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    res = task_service.add_subtask(db, task_id, subtask_in)
    return success_response(data=res, message="Subtask added successfully")

@router.post("/{task_id}/comments", response_model=APIResponse[dict])
def add_comment(
    task_id: int,
    comment_in: TaskCommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    res = task_service.add_comment(db, task_id, comment_in, user_id=current_user.id)
    return success_response(data=res, message="Comment added successfully")

@router.post("/{task_id}/time-entries", response_model=APIResponse[dict])
def log_time_entry(
    task_id: int,
    time_in: TimeEntryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    res = task_service.log_time(db, task_id, time_in, user_id=current_user.id)
    return success_response(data=res, message="Time logged successfully")

from typing import List, Optional, Tuple
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from app.core.exceptions import NotFoundException, ForbiddenException
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse, SubtaskCreate, TaskCommentCreate, TimeEntryCreate
from app.models.task import Task, TaskLabel, Subtask, TaskComment, TaskHistory, TimeEntry, ChecklistItem, TaskStatus

class TaskService:
    def __init__(self):
        self.task_repo = TaskRepository()

    def create_task(self, db: Session, task_in: TaskCreate, creator_id: int) -> TaskResponse:
        task_data = task_in.model_dump(exclude={"label_ids"})
        task_data["creator_id"] = creator_id
        
        task = self.task_repo.create(db, task_data)

        if task_in.label_ids:
            labels = db.query(TaskLabel).filter(TaskLabel.id.in_(task_in.label_ids)).all()
            task.labels = labels
            db.commit()

        # Log history
        history = TaskHistory(
            task_id=task.id,
            user_id=creator_id,
            field_changed="status",
            old_value=None,
            new_value=task.status.value if hasattr(task.status, 'value') else task.status
        )
        db.add(history)
        db.commit()
        db.refresh(task)

        return TaskResponse.model_validate(task)

    def get_task_by_id(self, db: Session, task_id: int) -> TaskResponse:
        task = self.task_repo.get_by_id(db, id=task_id)
        if not task:
            raise NotFoundException("Task", task_id)
        return TaskResponse.model_validate(task)

    def update_task(self, db: Session, task_id: int, task_in: TaskUpdate, user_id: int) -> TaskResponse:
        task = self.task_repo.get_by_id(db, id=task_id)
        if not task:
            raise NotFoundException("Task", task_id)

        update_data = task_in.model_dump(exclude_unset=True, exclude={"label_ids"})

        # Record history changes
        for field, new_val in update_data.items():
            old_val = getattr(task, field, None)
            if old_val != new_val:
                db.add(TaskHistory(
                    task_id=task.id,
                    user_id=user_id,
                    field_changed=field,
                    old_value=str(old_val),
                    new_value=str(new_val)
                ))

        if "status" in update_data and update_data["status"] == TaskStatus.DONE:
            update_data["completed_at"] = datetime.now(timezone.utc)
            update_data["progress_percentage"] = 100

        task = self.task_repo.update(db, task, update_data)

        if task_in.label_ids is not None:
            labels = db.query(TaskLabel).filter(TaskLabel.id.in_(task_in.label_ids)).all()
            task.labels = labels
            db.commit()

        db.refresh(task)
        return TaskResponse.model_validate(task)

    def add_subtask(self, db: Session, task_id: int, subtask_in: SubtaskCreate) -> dict:
        task = self.task_repo.get_by_id(db, id=task_id)
        if not task:
            raise NotFoundException("Task", task_id)

        subtask = Subtask(
            task_id=task_id,
            title=subtask_in.title,
            is_completed=subtask_in.is_completed,
            assigned_to_id=subtask_in.assigned_to_id
        )
        db.add(subtask)
        db.commit()
        db.refresh(subtask)
        return {"id": subtask.id, "title": subtask.title, "is_completed": subtask.is_completed}

    def add_comment(self, db: Session, task_id: int, comment_in: TaskCommentCreate, user_id: int) -> dict:
        task = self.task_repo.get_by_id(db, id=task_id)
        if not task:
            raise NotFoundException("Task", task_id)

        comment = TaskComment(
            task_id=task_id,
            user_id=user_id,
            content=comment_in.content
        )
        db.add(comment)
        db.commit()
        db.refresh(comment)
        return {"id": comment.id, "content": comment.content, "created_at": comment.created_at}

    def log_time(self, db: Session, task_id: int, time_in: TimeEntryCreate, user_id: int) -> dict:
        task = self.task_repo.get_by_id(db, id=task_id)
        if not task:
            raise NotFoundException("Task", task_id)

        entry = TimeEntry(
            task_id=task_id,
            user_id=user_id,
            hours_logged=time_in.hours_logged,
            description=time_in.description
        )
        task.actual_hours = (task.actual_hours or 0.0) + time_in.hours_logged
        db.add(entry)
        db.commit()
        return {"id": entry.id, "hours_logged": entry.hours_logged, "total_task_actual_hours": task.actual_hours}

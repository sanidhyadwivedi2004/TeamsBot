from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field
from app.models.task import TaskStatus, TaskPriority
from app.schemas.user import UserResponse

class TaskLabelSchema(BaseModel):
    id: int
    name: str
    color_code: str

    class Config:
        from_attributes = True

class SubtaskBase(BaseModel):
    title: str
    is_completed: bool = False
    assigned_to_id: Optional[int] = None

class SubtaskCreate(SubtaskBase):
    pass

class SubtaskResponse(SubtaskBase):
    id: int
    task_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ChecklistItemBase(BaseModel):
    content: str
    is_checked: bool = False

class ChecklistItemCreate(ChecklistItemBase):
    pass

class ChecklistItemResponse(ChecklistItemBase):
    id: int
    task_id: int

    class Config:
        from_attributes = True

class TaskCommentBase(BaseModel):
    content: str

class TaskCommentCreate(TaskCommentBase):
    pass

class TaskCommentResponse(TaskCommentBase):
    id: int
    task_id: int
    user_id: int
    author: Optional[UserResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True

class TaskAttachmentResponse(BaseModel):
    id: int
    file_name: str
    file_url: str
    file_type: Optional[str] = None
    file_size_bytes: int
    created_at: datetime

    class Config:
        from_attributes = True

class TimeEntryCreate(BaseModel):
    hours_logged: float = Field(..., gt=0)
    description: Optional[str] = None

class TimeEntryResponse(TimeEntryCreate):
    id: int
    task_id: int
    user_id: int
    user: Optional[UserResponse] = None
    date_logged: datetime

    class Config:
        from_attributes = True

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    start_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    estimated_hours: Optional[float] = 0.0
    actual_hours: Optional[float] = 0.0
    progress_percentage: Optional[int] = 0
    is_recurring: Optional[bool] = False
    recurrence_rule: Optional[str] = None
    assignee_id: Optional[int] = None
    department_id: Optional[int] = None
    label_ids: Optional[List[int]] = []

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    start_date: Optional[datetime] = None
    due_date: Optional[datetime] = None
    estimated_hours: Optional[float] = None
    actual_hours: Optional[float] = None
    progress_percentage: Optional[int] = None
    is_recurring: Optional[bool] = None
    recurrence_rule: Optional[str] = None
    is_archived: Optional[bool] = None
    assignee_id: Optional[int] = None
    department_id: Optional[int] = None
    label_ids: Optional[List[int]] = None

class TaskResponse(TaskBase):
    id: int
    creator_id: int
    completed_at: Optional[datetime] = None
    is_archived: bool
    created_at: datetime
    updated_at: datetime
    assignee: Optional[UserResponse] = None
    creator: Optional[UserResponse] = None
    labels: List[TaskLabelSchema] = []
    subtasks: List[SubtaskResponse] = []
    checklists: List[ChecklistItemResponse] = []
    comments: List[TaskCommentResponse] = []
    attachments: List[TaskAttachmentResponse] = []

    class Config:
        from_attributes = True

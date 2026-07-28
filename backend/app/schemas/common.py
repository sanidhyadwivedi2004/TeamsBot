from typing import Optional, Generic, TypeVar, List
from pydantic import BaseModel, Field

T = TypeVar("T")

class PaginationParams(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=10, ge=1, le=100)
    sort_by: Optional[str] = "id"
    sort_order: Optional[str] = "desc"  # asc or desc

class SearchFilterParams(PaginationParams):
    search: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    assignee_id: Optional[int] = None
    department_id: Optional[int] = None
    is_archived: Optional[bool] = False

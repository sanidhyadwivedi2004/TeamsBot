from typing import Generic, TypeVar, Optional, Any, List
from pydantic import BaseModel

T = TypeVar("T")

class MetaData(BaseModel):
    page: Optional[int] = None
    page_size: Optional[int] = None
    total_items: Optional[int] = None
    total_pages: Optional[int] = None

class APIResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str = "Operation completed successfully"
    data: Optional[T] = None
    meta: Optional[MetaData] = None
    errors: Optional[Any] = None

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int

def success_response(data: Any = None, message: str = "Success", meta: Optional[MetaData] = None) -> dict:
    return {
        "success": True,
        "message": message,
        "data": data,
        "meta": meta,
        "errors": None
    }

def error_response(message: str = "An error occurred", errors: Any = None) -> dict:
    return {
        "success": False,
        "message": message,
        "data": None,
        "meta": None,
        "errors": errors
    }

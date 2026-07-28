from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user, require_roles
from app.core.responses import success_response, APIResponse, PaginatedResponse, MetaData
from app.core.exceptions import NotFoundException
from app.schemas.user import UserResponse, UserUpdate
from app.repositories.user_repository import UserRepository
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Employees & Users"])
user_repo = UserRepository()

@router.get("", response_model=APIResponse[PaginatedResponse[UserResponse]])
def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    skip = (page - 1) * page_size
    if search:
        users = user_repo.search_users(db, query_str=search, skip=skip, limit=page_size)
        total = len(users)
    else:
        users = user_repo.get_all(db, skip=skip, limit=page_size)
        total = user_repo.count(db)

    user_list = [UserResponse.model_validate(u) for u in users]
    total_pages = (total + page_size - 1) // page_size

    paginated_data = PaginatedResponse(
        items=user_list,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(
        data=paginated_data,
        message="Users retrieved successfully",
        meta=MetaData(page=page, page_size=page_size, total_items=total, total_pages=total_pages)
    )

@router.get("/workload", response_model=APIResponse[List[dict]])
def get_workload_stats(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    stats = user_repo.get_employee_workload(db)
    return success_response(data=stats, message="Workload statistics calculated")

@router.get("/{user_id}", response_model=APIResponse[UserResponse])
def get_user_by_id(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    user = user_repo.get_by_id(db, id=user_id)
    if not user:
        raise NotFoundException("User", user_id)
    return success_response(data=UserResponse.model_validate(user), message="User details retrieved")

@router.put("/{user_id}", response_model=APIResponse[UserResponse])
def update_user(
    user_id: int,
    user_in: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["Admin", "Manager"]))
):
    user = user_repo.get_by_id(db, id=user_id)
    if not user:
        raise NotFoundException("User", user_id)
    
    updated_user = user_repo.update(db, user, user_in.model_dump(exclude_unset=True))
    return success_response(data=UserResponse.model_validate(updated_user), message="User updated successfully")

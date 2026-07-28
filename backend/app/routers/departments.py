from typing import List
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user, require_roles
from app.core.responses import success_response, APIResponse
from app.schemas.organization import DepartmentCreate, DepartmentResponse, TeamCreate, TeamResponse
from app.repositories.organization_repository import DepartmentRepository, TeamRepository
from app.models.user import User

router = APIRouter(prefix="/departments", tags=["Departments & Teams"])
dept_repo = DepartmentRepository()
team_repo = TeamRepository()

@router.get("", response_model=APIResponse[List[dict]])
def get_departments(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    skip = (page - 1) * page_size
    depts = dept_repo.get_all_with_counts(db, skip=skip, limit=page_size)
    return success_response(data=depts, message="Departments list retrieved")

@router.post("", response_model=APIResponse[DepartmentResponse], status_code=status.HTTP_201_CREATED)
def create_department(
    dept_in: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["Admin"]))
):
    dept = dept_repo.create(db, dept_in.model_dump())
    return success_response(data=DepartmentResponse.model_validate(dept), message="Department created")

@router.get("/teams", response_model=APIResponse[List[dict]])
def get_teams(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    skip = (page - 1) * page_size
    teams = team_repo.get_all_with_counts(db, skip=skip, limit=page_size)
    return success_response(data=teams, message="Teams list retrieved")

@router.post("/teams", response_model=APIResponse[TeamResponse], status_code=status.HTTP_201_CREATED)
def create_team(
    team_in: TeamCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(["Admin", "Manager"]))
):
    team = team_repo.create(db, team_in.model_dump())
    return success_response(data=TeamResponse.model_validate(team), message="Team created")

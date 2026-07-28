from typing import List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.repositories.base import BaseRepository
from app.models.organization import Department, Team, Skill
from app.models.user import User

class DepartmentRepository(BaseRepository[Department]):
    def __init__(self):
        super().__init__(Department)

    def get_all_with_counts(self, db: Session, skip: int = 0, limit: int = 10) -> List[dict]:
        departments = db.query(Department).filter(Department.is_deleted == False).offset(skip).limit(limit).all()
        result = []
        for dept in departments:
            member_count = db.query(func.count(User.id)).filter(
                User.department_id == dept.id, User.is_deleted == False
            ).scalar() or 0
            
            result.append({
                "id": dept.id,
                "name": dept.name,
                "code": dept.code,
                "description": dept.description,
                "head_id": dept.head_id,
                "created_at": dept.created_at,
                "updated_at": dept.updated_at,
                "member_count": member_count
            })
        return result

class TeamRepository(BaseRepository[Team]):
    def __init__(self):
        super().__init__(Team)

    def get_all_with_counts(self, db: Session, skip: int = 0, limit: int = 10) -> List[dict]:
        teams = db.query(Team).filter(Team.is_deleted == False).offset(skip).limit(limit).all()
        result = []
        for team in teams:
            member_count = db.query(func.count(User.id)).filter(
                User.team_id == team.id, User.is_deleted == False
            ).scalar() or 0
            
            result.append({
                "id": team.id,
                "name": team.name,
                "description": team.description,
                "department_id": team.department_id,
                "lead_id": team.lead_id,
                "created_at": team.created_at,
                "updated_at": team.updated_at,
                "member_count": member_count
            })
        return result

class SkillRepository(BaseRepository[Skill]):
    def __init__(self):
        super().__init__(Skill)

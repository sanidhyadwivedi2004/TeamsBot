from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field

class RoleResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    job_title: Optional[str] = None
    phone_number: Optional[str] = None
    avatar_url: Optional[str] = None
    department_id: Optional[int] = None
    team_id: Optional[int] = None
    manager_id: Optional[int] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)
    role_ids: Optional[List[int]] = []

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    job_title: Optional[str] = None
    phone_number: Optional[str] = None
    avatar_url: Optional[str] = None
    department_id: Optional[int] = None
    team_id: Optional[int] = None
    manager_id: Optional[int] = None
    is_active: Optional[bool] = None

class UserPasswordUpdate(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=6)

class UserResponse(UserBase):
    id: int
    is_active: bool
    is_superuser: bool
    roles: List[RoleResponse] = []
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserResponse

class TokenPayload(BaseModel):
    sub: Optional[str] = None
    roles: List[str] = []

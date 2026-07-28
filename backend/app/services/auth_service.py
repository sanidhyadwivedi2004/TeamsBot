from typing import Optional
from sqlalchemy.orm import Session
from app.core.security import verify_password, get_password_hash, create_access_token, create_refresh_token
from app.core.config import settings
from app.core.exceptions import UnauthorizedException, ConflictException, NotFoundException
from app.repositories.user_repository import UserRepository, RoleRepository
from app.schemas.user import UserCreate, Token, UserResponse
from app.models.user import User, Role

class AuthService:
    def __init__(self):
        self.user_repo = UserRepository()
        self.role_repo = RoleRepository()

    def register_user(self, db: Session, user_in: UserCreate) -> UserResponse:
        existing_user = self.user_repo.get_by_email(db, email=user_in.email)
        if existing_user:
            raise ConflictException(f"User with email '{user_in.email}' already exists")

        hashed_pw = get_password_hash(user_in.password)
        user_data = user_in.model_dump(exclude={"password", "role_ids"})
        user_data["hashed_password"] = hashed_pw

        user = self.user_repo.create(db, user_data)

        # Assign default 'Employee' role if none provided
        if user_in.role_ids:
            roles = db.query(Role).filter(Role.id.in_(user_in.role_ids)).all()
            user.roles = roles
        else:
            default_role = self.role_repo.get_by_name(db, name="Employee")
            if not default_role:
                default_role = Role(name="Employee", description="Standard Employee User")
                db.add(default_role)
                db.commit()
            user.roles = [default_role]

        db.commit()
        db.refresh(user)
        return UserResponse.model_validate(user)

    def authenticate_user(self, db: Session, email: str, password: str) -> Token:
        user = self.user_repo.get_by_email(db, email=email)
        if not user or not verify_password(password, user.hashed_password):
            raise UnauthorizedException("Invalid email or password")

        if not user.is_active or user.is_deleted:
            raise UnauthorizedException("Account is disabled or deactivated")

        role_names = [role.name for role in user.roles]
        access_token = create_access_token(subject=user.id, roles=role_names)
        refresh_token = create_refresh_token(subject=user.id)

        return Token(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            user=UserResponse.model_validate(user)
        )

    def seed_default_admin(self, db: Session):
        # Create standard roles
        for r_name in ["Admin", "Manager", "Employee"]:
            if not self.role_repo.get_by_name(db, name=r_name):
                role = Role(name=r_name, description=f"{r_name} System Role")
                db.add(role)
        db.commit()

        # Seed initial admin
        admin = self.user_repo.get_by_email(db, email=settings.FIRST_SUPERADMIN_EMAIL)
        if not admin:
            admin_role = self.role_repo.get_by_name(db, name="Admin")
            admin_user = User(
                email=settings.FIRST_SUPERADMIN_EMAIL,
                hashed_password=get_password_hash(settings.FIRST_SUPERADMIN_PASSWORD),
                full_name=settings.FIRST_SUPERADMIN_NAME,
                is_superuser=True,
                is_active=True,
                job_title="Chief Technology Officer",
                roles=[admin_role] if admin_role else []
            )
            db.add(admin_user)
            db.commit()

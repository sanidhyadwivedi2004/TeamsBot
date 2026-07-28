from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.models.base import AuditMixin

class Department(Base, AuditMixin):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    code = Column(String(20), unique=True, nullable=False)

    # Manager of department
    head_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    head = relationship("User", foreign_keys=[head_id])

    # Members
    members = relationship("User", foreign_keys="[User.department_id]", back_populates="department")
    teams = relationship("Team", back_populates="department", cascade="all, delete-orphan")

class Team(Base, AuditMixin):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    description = Column(Text, nullable=True)
    department_id = Column(Integer, ForeignKey("departments.id", ondelete="CASCADE"), nullable=False)

    lead_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    lead = relationship("User", foreign_keys=[lead_id])

    department = relationship("Department", back_populates="teams")
    members = relationship("User", foreign_keys="[User.team_id]", back_populates="team")

class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, index=True)
    category = Column(String(50), nullable=True)

class EmployeeSkill(Base):
    __tablename__ = "employee_skills"

    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    skill_id = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"), primary_key=True)
    proficiency_level = Column(String(20), default="Intermediate")  # Beginner, Intermediate, Expert

    user = relationship("User", back_populates="skills")
    skill = relationship("Skill")

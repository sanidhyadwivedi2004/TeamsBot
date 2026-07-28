from datetime import datetime, timezone
from sqlalchemy import Column, Integer, DateTime, String, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declared_attr
from app.core.database import Base

def utc_now():
    return datetime.now(timezone.utc)

class AuditMixin:
    created_at = Column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)
    deleted_at = Column(DateTime(timezone=True), nullable=True)
    is_deleted = Column(Boolean, default=False, nullable=False, index=True)

    @declared_attr
    def created_by_id(cls):
        return Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    @declared_attr
    def updated_by_id(cls):
        return Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    def soft_delete(self, user_id: int = None):
        self.is_deleted = True
        self.deleted_at = utc_now()
        if user_id:
            self.updated_by_id = user_id

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None

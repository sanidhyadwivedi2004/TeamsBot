from typing import Generic, TypeVar, Type, Optional, List, Any
from sqlalchemy.orm import Session
from sqlalchemy import select, func, desc, asc
from app.core.database import Base

ModelType = TypeVar("ModelType", bound=Base)

class BaseRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType]):
        self.model = model

    def get_by_id(self, db: Session, id: Any) -> Optional[ModelType]:
        query = db.query(self.model).filter(self.model.id == id)
        if hasattr(self.model, "is_deleted"):
            query = query.filter(self.model.is_deleted == False)
        return query.first()

    def get_all(
        self,
        db: Session,
        skip: int = 0,
        limit: int = 10,
        sort_by: str = "id",
        sort_order: str = "desc"
    ) -> List[ModelType]:
        query = db.query(self.model)
        if hasattr(self.model, "is_deleted"):
            query = query.filter(self.model.is_deleted == False)
        
        sort_attr = getattr(self.model, sort_by, self.model.id)
        if sort_order.lower() == "desc":
            query = query.order_by(desc(sort_attr))
        else:
            query = query.order_by(asc(sort_attr))

        return query.offset(skip).limit(limit).all()

    def count(self, db: Session) -> int:
        query = db.query(func.count(self.model.id))
        if hasattr(self.model, "is_deleted"):
            query = query.filter(self.model.is_deleted == False)
        return query.scalar() or 0

    def create(self, db: Session, obj_in: dict) -> ModelType:
        db_obj = self.model(**obj_in)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: ModelType, obj_in: dict) -> ModelType:
        for field, value in obj_in.items():
            if hasattr(db_obj, field) and value is not None:
                setattr(db_obj, field, value)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def soft_delete(self, db: Session, id: Any, user_id: Optional[int] = None) -> bool:
        db_obj = self.get_by_id(db, id)
        if not db_obj:
            return False
        if hasattr(db_obj, "soft_delete"):
            db_obj.soft_delete(user_id=user_id)
            db.commit()
            return True
        else:
            db.delete(db_obj)
            db.commit()
            return True

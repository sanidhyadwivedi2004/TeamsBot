from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.responses import success_response, APIResponse
from app.services.notification_service import NotificationService
from app.models.user import User

router = APIRouter(prefix="/notifications", tags=["In-App Notifications"])
notif_service = NotificationService()

@router.get("", response_model=APIResponse[List[dict]])
def get_my_notifications(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    notifs = notif_service.get_user_notifications(db, user_id=current_user.id)
    data = [
        {
            "id": n.id,
            "title": n.title,
            "message": n.message,
            "notification_type": n.notification_type,
            "link": n.link,
            "is_read": n.is_read,
            "created_at": n.created_at
        } for n in notifs
    ]
    return success_response(data=data, message="Notifications fetched")

@router.put("/{notification_id}/read", response_model=APIResponse[dict])
def mark_notification_read(
    notification_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    success = notif_service.mark_as_read(db, notification_id, current_user.id)
    return success_response(data={"success": success}, message="Notification updated")

@router.put("/read-all", response_model=APIResponse[dict])
def mark_all_read(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    count = notif_service.mark_all_read(db, current_user.id)
    return success_response(data={"updated_count": count}, message="All notifications marked as read")

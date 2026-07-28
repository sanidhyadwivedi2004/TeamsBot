from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.responses import success_response, APIResponse
from app.schemas.analytics import DashboardStatsResponse
from app.services.analytics_service import AnalyticsService
from app.models.user import User

router = APIRouter(prefix="/analytics", tags=["Executive Analytics"])
analytics_service = AnalyticsService()

@router.get("/dashboard", response_model=APIResponse[DashboardStatsResponse])
def get_dashboard_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    stats = analytics_service.get_dashboard_analytics(db)
    return success_response(data=stats, message="Executive analytics data generated")

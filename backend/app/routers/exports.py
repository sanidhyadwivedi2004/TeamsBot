from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.task import Task
from app.services.export_service import ExportService
from app.models.user import User

router = APIRouter(prefix="/exports", tags=["Report Exports"])

@router.get("/tasks/csv")
def export_tasks_csv(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    tasks = db.query(Task).filter(Task.is_deleted == False).all()
    csv_content = ExportService.tasks_to_csv(tasks)
    return Response(
        content=csv_content,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=tasks_report.csv"}
    )

@router.get("/tasks/excel")
def export_tasks_excel(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    tasks = db.query(Task).filter(Task.is_deleted == False).all()
    excel_content = ExportService.tasks_to_excel(tasks)
    return Response(
        content=excel_content,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=tasks_report.xlsx"}
    )

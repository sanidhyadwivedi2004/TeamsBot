import io
import pandas as pd
from typing import List
from app.models.task import Task

class ExportService:
    @staticmethod
    def tasks_to_csv(tasks: List[Task]) -> str:
        data = []
        for t in tasks:
            data.append({
                "ID": t.id,
                "Title": t.title,
                "Status": t.status.value if hasattr(t.status, 'value') else t.status,
                "Priority": t.priority.value if hasattr(t.priority, 'value') else t.priority,
                "Assignee": t.assignee.full_name if t.assignee else "Unassigned",
                "Creator": t.creator.full_name if t.creator else "System",
                "Estimated Hours": t.estimated_hours,
                "Actual Hours": t.actual_hours,
                "Progress %": t.progress_percentage,
                "Due Date": t.due_date.strftime("%Y-%m-%d") if t.due_date else "",
                "Created At": t.created_at.strftime("%Y-%m-%d %H:%M") if t.created_at else ""
            })
        df = pd.DataFrame(data)
        return df.to_csv(index=False)

    @staticmethod
    def tasks_to_excel(tasks: List[Task]) -> bytes:
        data = []
        for t in tasks:
            data.append({
                "Task ID": t.id,
                "Title": t.title,
                "Status": t.status.value if hasattr(t.status, 'value') else t.status,
                "Priority": t.priority.value if hasattr(t.priority, 'value') else t.priority,
                "Assignee": t.assignee.full_name if t.assignee else "Unassigned",
                "Creator": t.creator.full_name if t.creator else "System",
                "Estimated Hours": t.estimated_hours,
                "Actual Hours": t.actual_hours,
                "Progress %": t.progress_percentage,
                "Due Date": t.due_date.strftime("%Y-%m-%d") if t.due_date else "",
                "Created At": t.created_at.strftime("%Y-%m-%d %H:%M") if t.created_at else ""
            })
        df = pd.DataFrame(data)
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Task Report")
        return output.getvalue()

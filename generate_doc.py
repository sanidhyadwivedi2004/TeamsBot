import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def create_project_report_docx():
    doc = Document()

    # Set Margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Document Header Title
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = title_p.add_run("TaskPulse Enterprise SaaS Platform")
    run_title.font.name = "Calibri"
    run_title.font.size = Pt(26)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(29, 78, 216)  # Enterprise Blue

    subtitle_p = doc.add_paragraph()
    subtitle_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = subtitle_p.add_run("Comprehensive Software Engineering & Project Architecture Report")
    run_sub.font.name = "Calibri"
    run_sub.font.size = Pt(14)
    run_sub.font.italic = True
    run_sub.font.color.rgb = RGBColor(100, 116, 139)

    doc.add_paragraph()  # spacing

    # 1. Executive Summary
    h1 = doc.add_heading("1. Executive Summary", level=1)
    h1.runs[0].font.color.rgb = RGBColor(15, 23, 42)

    p1 = doc.add_paragraph(
        "TaskPulse Enterprise is a production-grade, multi-tenant capable Task & Project Management SaaS platform "
        "designed to deliver Jira/Linear-grade efficiency, real-time executive analytics, granular RBAC security, "
        "and dynamic multi-view task management."
    )
    p1.runs[0].font.size = Pt(11)

    # Key Tech Highlights Table
    table = doc.add_table(rows=5, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'

    headers = [("Parameter", "Specification"),
               ("Backend Stack", "FastAPI (Python 3.12), SQLAlchemy 2.0 ORM, Pydantic v2, PyJWT, SlowAPI"),
               ("Frontend Stack", "React 18, Vite 5, TypeScript 5, TailwindCSS 3.4, Recharts, Framer Motion"),
               ("Database & Auditing", "SQLite / MySQL 8.0 with Soft Deletes (deleted_at) & Audit Logging"),
               ("DevOps & CI/CD", "Docker, Docker Compose, Multi-Stage Builds, GitHub Actions CI Pipeline")]

    for row_idx, (col1, col2) in enumerate(headers):
        row_cells = table.rows[row_idx].cells
        row_cells[0].text = col1
        row_cells[1].text = col2
        if row_idx == 0:
            for cell in row_cells:
                cell.paragraphs[0].runs[0].font.bold = True

    doc.add_paragraph()

    # 2. Live Application Screenshots
    h2 = doc.add_heading("2. Application Interface & Screenshots", level=1)
    h2.runs[0].font.color.rgb = RGBColor(15, 23, 42)

    artifacts_dir = r"C:\Users\sanid\.gemini\antigravity-ide\brain\daff8984-8a7e-47f6-ad5e-c4f0402557ec"

    screenshots = [
        ("executive_dashboard_1785234822804.png", "Figure 1: Executive Analytics Dashboard (Real-time KPIs & Completion Trends)"),
        ("tasks_kanban_1785234838993.png", "Figure 2: Tasks Workspace — Kanban Drag & Drop Status Columns"),
        ("tasks_table_1785234855081.png", "Figure 3: Tasks Workspace — Structured Table View"),
        ("employees_directory_1785234872350.png", "Figure 4: Employee & Corporate Directory"),
        ("reports_analytics_1785234886992.png", "Figure 5: Reports & Export Center (Excel / CSV Downloads)")
    ]

    for img_name, caption in screenshots:
        img_path = os.path.join(artifacts_dir, img_name)
        if os.path.exists(img_path):
            doc.add_paragraph()
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.add_run().add_picture(img_path, width=Inches(6.0))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run_cap = p_cap.add_run(caption)
            run_cap.font.size = Pt(9.5)
            run_cap.font.italic = True
            run_cap.font.color.rgb = RGBColor(100, 116, 139)

    doc.add_paragraph()

    # 3. Architecture & Features
    h3 = doc.add_heading("3. Core SaaS Features & Capabilities", level=1)
    h3.runs[0].font.color.rgb = RGBColor(15, 23, 42)

    features = [
        ("Multi-View Task Workspace", "Offers Kanban Board with status transitions, filterable Table View, Calendar View, and Search."),
        ("Executive Analytics Engine", "Displays completion rates, 7-day completion trends, status pie charts, department productivity, and workload indices."),
        ("Security & RBAC", "Role-Based Access Control (Admin, Manager, Employee), JWT authentication with refresh tokens, password hashing, and rate limiting."),
        ("Task Operations", "Subtasks, Checklists, Task Dependencies, Recurring Rule Engine, Time Logging, Comments, and Attachments."),
        ("Export Center", "One-click generation of Excel spreadsheets (.xlsx) and raw CSV reports.")
    ]

    for title, desc in features:
        p_feat = doc.add_paragraph(style='List Bullet')
        run_bold = p_feat.add_run(f"{title}: ")
        run_bold.font.bold = True
        p_feat.add_run(desc)

    doc.add_paragraph()

    # 4. Default Admin Credentials
    h4 = doc.add_heading("4. Default Credentials & Quickstart", level=1)
    h4.runs[0].font.color.rgb = RGBColor(15, 23, 42)

    p_cred = doc.add_paragraph()
    p_cred.add_run("Default Admin Account: ").font.bold = True
    p_cred.add_run("admin@taskpulse.io / Admin@123456\n")
    p_cred.add_run("FastAPI Backend Endpoint: ").font.bold = True
    p_cred.add_run("http://localhost:8000/api/v1/docs\n")
    p_cred.add_run("React Frontend URL: ").font.bold = True
    p_cred.add_run("http://localhost:5173\n")

    # Output file
    output_path = r"c:\Users\sanid\Desktop\TO DO LIST APP\TaskPulse_Enterprise_Project_Report.docx"
    doc.save(output_path)
    print(f"Word document created successfully at: {output_path}")

if __name__ == "__main__":
    create_project_report_docx()

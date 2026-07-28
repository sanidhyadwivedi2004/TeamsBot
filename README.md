# TaskPulse Enterprise SaaS Platform

[![CI/CD Pipeline](https://github.com/enterprise/taskpulse/actions/workflows/ci.yml/badge.svg)](https.github.com/enterprise/taskpulse/actions)
[![FastAPI Version](https://img.shields.io/badge/FastAPI-0.110.0-009688.svg)](https://fastapi.tiangolo.com/)
[![React Version](https://img.shields.io/badge/React-18.2.0-61DAFB.svg)](https://reactjs.org/)
[![License](https://img.shields.io/badge/License-Enterprise-blue.svg)]()

**TaskPulse Enterprise** is a production-grade, multi-tenant capable Task & Project Management SaaS platform designed to deliver Jira/Linear-grade efficiency, real-time executive analytics, granular RBAC security, and dynamic multi-view task management.

---

## 🏛️ System Architecture

```mermaid
graph TD
    Client["React Vite SPA (TypeScript + TailwindCSS + Framer Motion)"]
    API["FastAPI App (Async Engine, JWT Auth, RBAC Guard Middleware)"]
    DB[(SQLAlchemy 2.0 ORM / MySQL Database)]
    Analytics["Executive Analytics Engine (Recharts Data Provider)"]
    Export["Export Engine (Pandas CSV & OpenPyXL Excel)"]

    Client -->|HTTPS / REST API| API
    API -->|ORM Transactions| DB
    API -->|Real-time Aggregations| Analytics
    API -->|Stream Binary Downloads| Export
```

---

## 📊 Database Schema (Entity Relationship Diagram)

```mermaid
erDiagram
    USERS ||--o{ TASKS : "assigned / created"
    USERS }|--|| ROLES : "has roles"
    USERS }|--o| DEPARTMENTS : "belongs to"
    DEPARTMENTS ||--o{ TEAMS : "has teams"
    TASKS ||--o{ SUBTASKS : "contains"
    TASKS ||--o{ TASK_COMMENTS : "has comments"
    TASKS ||--o{ TIME_ENTRIES : "logs time"
    TASKS ||--o{ CHECKLIST_ITEMS : "checklist"
    TASKS }|--|{ TASK_LABELS : "tagged with"
```

---

## 🚀 Key Enterprise Features

- **⚡ Multi-View Task Workspace**: Interactive Kanban Board with Drag & Drop status updates, Filterable Table View, Calendar View, and Search.
- **📈 Executive Analytics Dashboard**: Real-time KPI StatCards, 7-Day Completion Trend charts, Status breakdowns, Department Productivity metrics, and Employee Workload indices.
- **🔐 Enterprise Security & RBAC**: Role-Based Access Control (Admin, Manager, Employee), Password Complexity Policies, Account Lockouts, Security Headers (HSTS, CSP, X-Frame-Options), Rate Limiting (120 req/min).
- **⏱️ Task Tracking Engine**: Subtasks, Checklists, Task Dependencies, Recurring Rule Engine, Estimated vs. Actual Hours, and Activity History logs.
- **📥 Export Center**: One-click exports of task reports into fully formatted Excel spreadsheets (.xlsx) and CSV files.
- **🔔 Notification Center**: In-app notifications for task assignments, deadline alerts, and status changes.

---

## 📁 Repository Directory Structure

```
├── backend/
│   ├── app/
│   │   ├── core/           # Config, Security, Database, Middlewares, Exception Handlers
│   │   ├── models/         # SQLAlchemy 2.0 Normalized Models (User, Task, Department, Notification, etc.)
│   │   ├── repositories/   # Base Repository & Specialized Data Access Objects
│   │   ├── schemas/        # Pydantic v2 Schemas & Response Envelopes
│   │   ├── services/       # Core Business Logic (Auth, Task, Analytics, Notification, Export)
│   │   ├── routers/        # API Endpoints (/auth, /tasks, /users, /analytics, /exports)
│   │   └── main.py         # FastAPI App Entrypoint
│   ├── tests/              # Pytest Unit & Integration Test Suite
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/     # UI Components (Kanban, Table, Detail Drawer, Navbar, Sidebar, StatCard)
│   │   ├── context/        # Auth & Theme Context Providers
│   │   ├── pages/          # Dashboard, Tasks, Employees, Departments, Analytics, Profile, Settings
│   │   ├── services/       # Axios API client with JWT interceptor
│   │   └── types/          # Domain TypeScript interfaces
│   ├── package.json
│   └── vite.config.ts
├── .github/workflows/ci.yml # GitHub Actions CI Configuration
└── docker-compose.yml       # Production Multi-Container Orchestration
```

---

## 🛠️ Quickstart & Local Setup Guide

### Prerequisites
- **Python 3.12+**
- **Node.js 20+**
- **Docker & Docker Compose** (Optional)

### 1. Backend Setup
```bash
cd backend
python -m venv venv
# On Windows: venv\Scripts\activate
# On Linux/macOS: source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
> Backend running at: `http://localhost:8000` | OpenAPI Docs at: `http://localhost:8000/api/v1/docs`

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
> Frontend running at: `http://localhost:5173`

---

## 🐳 Docker Deployment

To spin up the entire production stack (FastAPI Backend + React Frontend + MySQL DB):

```bash
docker-compose up --build -d
```

---

## 🧪 Running Automated Tests

```bash
# Run backend pytest suite
cd backend
pytest tests/ -v

# Run frontend build verification
cd frontend
npm run build
```

---

## 🔑 Default Administrator Credentials

| Role | Email | Password |
| :--- | :--- | :--- |
| **Super Admin** | `admin@taskpulse.io` | `Admin@123456` |

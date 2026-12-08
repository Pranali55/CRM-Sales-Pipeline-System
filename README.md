# CRM & Sales Pipeline System

A full-stack CRM starter built with **Python, FastAPI, PostgreSQL, SQLAlchemy, HTML, CSS and JavaScript**. It helps sales teams manage prospects, track deals through pipeline stages, record follow-up activities and monitor pipeline performance.

## Features

- User registration and JWT-based login
- Argon2 password hashing
- Create, list, search, filter, update and delete leads
- Pipeline stages: new, contacted, qualified, proposal, negotiation, won and lost
- Deal value and expected close date tracking
- Lead activity timeline with follow-up dates
- Dashboard KPIs: total leads, open pipeline value and won revenue
- Pipeline distribution chart
- Swagger / OpenAPI documentation
- Pytest API tests and Docker Compose setup

## Technology

- Python 3.11+
- FastAPI and Pydantic
- PostgreSQL and SQLAlchemy 2
- psycopg 3
- JWT and Argon2
- Vanilla JavaScript, CSS, HTML and Chart.js
- Pytest

## Windows setup (PowerShell)

### 1. Requirements
Install Python 3.11 or newer and PostgreSQL 15+ (or use Docker Desktop).

### 2. Create and activate a virtual environment

```powershell
py -3.11 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Create PostgreSQL database and user

Open pgAdmin Query Tool or `psql` and run:

```sql
CREATE USER crm_user WITH PASSWORD 'change-this-password';
CREATE DATABASE crm_db OWNER crm_user;
```

### 4. Configure environment

```powershell
Copy-Item .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Put the generated secret in `.env`, and set `DATABASE_URL` to your PostgreSQL credentials. Never commit `.env`.

### 5. Run the application

```powershell
uvicorn app.main:app --reload
```

Open:
- App: http://127.0.0.1:8000
- Swagger API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

The app creates its tables automatically at startup for this starter project.

## Run tests

```powershell
pytest -v
```

The tests use an isolated in-memory SQLite database. The application itself uses PostgreSQL through `DATABASE_URL`.

## Run with Docker

```powershell
docker compose up --build
```

Open http://127.0.0.1:8000. Stop containers:

```powershell
docker compose down
```

To also delete the local database volume (this permanently deletes its data):

```powershell
docker compose down -v
```

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register` | Create account |
| POST | `/api/auth/login` | Get JWT |
| POST | `/api/leads` | Create lead |
| GET | `/api/leads` | List/search/filter own leads |
| GET | `/api/leads/{id}` | Get one lead |
| PATCH | `/api/leads/{id}` | Update lead |
| DELETE | `/api/leads/{id}` | Delete lead |
| POST | `/api/leads/{id}/activities` | Add activity |
| GET | `/api/leads/{id}/activities` | List activity history |
| GET | `/api/dashboard/summary` | Dashboard metrics |

All lead, activity and dashboard endpoints require `Authorization: Bearer <token>`.

## Suggested demo flow

1. Register a user and sign in.
2. Add a few sample leads from different sources.
3. Search by company/contact and filter by pipeline stage.
4. Use **Next stage** to move a lead through the sales funnel.
5. Open `/docs` to demonstrate the API and add a follow-up activity.

## GitHub upload

Create an empty GitHub repository named `CRM-Sales-Pipeline-System`, then run from this project folder:

```powershell
git init
git add .
git commit -m "Initial commit: CRM and Sales Pipeline System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/CRM-Sales-Pipeline-System.git
git push -u origin main
```

Repository description:

> Full-stack CRM and Sales Pipeline application built with FastAPI, PostgreSQL and JavaScript. Includes JWT authentication, lead management, deal tracking, activity history, sales dashboards and REST APIs.

## Resume bullet points

**CRM & Sales Pipeline System | Python, FastAPI, PostgreSQL**
- Built a full-stack CRM application with secure JWT authentication and user-scoped lead management.
- Developed REST APIs for lead lifecycle management, sales activities, search and pipeline filtering using FastAPI and SQLAlchemy.
- Implemented sales dashboards to track open pipeline value, won revenue and lead distribution by stage.
- Added PostgreSQL persistence, Docker-based local deployment and automated API tests with Pytest.

## Important production-hardening work

This is a portfolio starter, not a production CRM. Before deployment, add database migrations (Alembic), role-based access control, refresh-token rotation and secure token storage, rate limiting, audit logs, structured logging, backups, HTTPS, secret management and broader tests. The UI uses browser local storage for a demo token; replace this with a secure production authentication design before real use.

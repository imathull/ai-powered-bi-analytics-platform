# AI Powered BI Analytics Platform

A portfolio-ready analytics platform that combines SQL, Python, FastAPI, React, machine learning, business KPIs, report exports, API integration, and Power BI handoff assets.

The project is designed as a realistic mini BI system: users upload sales data, the backend cleans and stores it, analytics APIs calculate KPIs, an ML service forecasts revenue, and the dashboard presents business-ready insights.

## What This Demonstrates

| Skill | Included |
| --- | --- |
| SQL schema design and aggregation | Yes |
| Python, pandas, numpy | Yes |
| FastAPI backend APIs | Yes |
| JWT authentication and roles | Yes |
| CSV and Excel upload processing | Yes |
| Data cleaning and anomaly detection | Yes |
| Machine learning forecasting | Yes |
| React dashboard UI | Yes |
| Report generation | Yes |
| Power BI integration assets | Yes |
| Cloud deployment planning | Yes |
| GitHub portfolio documentation | Yes |

## Project Structure

```text
.
├── backend/              FastAPI API, SQL models, analytics, ML, reports
├── frontend/             React dashboard app
├── data/                 Sample sales dataset
├── powerbi/              Power BI SQL queries and dashboard guidance
├── cloud/                AWS and Azure deployment notes
└── docs/                 Architecture and resume material
```

## Quick Start

### Backend

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

The backend defaults to SQLite for local use and creates a seeded demo account:

```text
admin@example.com
admin123
```

API docs are available at [http://localhost:8000/docs](http://localhost:8000/docs).

### Frontend

```powershell
cd frontend
npm.cmd install
npm.cmd run dev -- --host 127.0.0.1
```

If your PowerShell execution policy allows npm scripts directly, `npm install` and `npm run dev` work too.

Open [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Sample Files

- `data/sample_sales.csv` is the seeded demo dataset.
- `data/upload_test_sales.csv` is a smaller file for testing uploads, duplicate removal, missing-value fixes, computed revenue, and anomaly detection.

## Docker Compose

```powershell
docker compose up --build
```

This starts:

| Service | URL |
| --- | --- |
| Frontend | http://localhost:5173 |
| Backend | http://localhost:8000 |
| PostgreSQL | localhost:5432 |

## Core Modules

1. **Authentication**
   Signup, login, password hashing, JWT tokens, admin/analyst/viewer roles.

2. **Data Upload**
   CSV and Excel uploads with validation, duplicate detection, and storage.

3. **Data Cleaning**
   Column standardization, null handling, duplicate removal, date parsing, revenue/profit calculation, and anomaly flags.

4. **SQL Database**
   Users, datasets, sales transactions, and upload quality metrics.

5. **Business Analytics**
   Revenue, profit, margin, growth, top customers, category trends, and region performance.

6. **Machine Learning**
   Linear regression forecasting over monthly revenue.

7. **Smart Insights**
   Rule-based AI-style insight generation from KPI movements, categories, regions, and forecast direction.

8. **Reports**
   PDF executive reports and Excel exports.

9. **API Integrations**
   Currency and weather endpoints using public REST APIs with graceful fallback.

10. **Power BI**
    SQL queries and modeling notes for building a production BI dashboard from the same PostgreSQL database.

## Resume Summary

**AI Powered BI Analytics Platform**  
Built a full-stack analytics platform integrating SQL, Python, FastAPI, React, Power BI assets, machine learning, and cloud deployment planning to generate automated business insights, dashboards, forecasting, and KPI reports from uploaded sales data.

More resume bullets are in [docs/resume.md](docs/resume.md).

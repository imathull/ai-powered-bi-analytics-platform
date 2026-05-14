# AI Powered BI Analytics Platform

**Live Demo**: [https://ai-powered-bi-analytics-platform.vercel.app/](https://ai-powered-bi-analytics-platform.vercel.app/)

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

## Free Deployment Plan

This guide outlines how to deploy the AI Powered BI Analytics Platform completely for free, using Vercel (for the Frontend) and Render (for the Backend).

### Target Services

| Service | Purpose | Cost |
| --- | --- | --- |
| **Vercel** | Host the React (Vite) frontend | Free Tier |
| **Render** | Host the FastAPI backend | Free Tier |
| **SQLite** | Local file-based database for the backend | Free |

> **Note**: Render's free tier spins down after 15 minutes of inactivity. When it spins back up, the local SQLite database (`analytics.db`) will be reset because the free tier uses ephemeral storage. If you need persistent data for free, we recommend creating a free PostgreSQL database on [Neon.tech](https://neon.tech/) and updating the `DATABASE_URL` environment variable.

### Step-by-Step Deployment Guide

#### 1. Push Your Code to GitHub
1. Create a free account on [GitHub](https://github.com/).
2. Create a new repository and push this local project code to it.

#### 2. Deploy the Backend on Render
1. Create a free account on [Render](https://render.com/).
2. In the Render Dashboard, click **New** -> **Web Service**.
3. Connect your GitHub repository.
4. Fill in the deployment details:
   - **Name**: `ai-bi-backend` (or any name you prefer)
   - **Environment**: `Docker` (Render will automatically detect the `backend/Dockerfile` if you specify it)
   - **Docker Command/Context**: Render should automatically build it. If it asks for the Dockerfile path, provide `backend/Dockerfile`.
   - **Instance Type**: `Free`
5. Click **Advanced** and set the following Environment Variables:
   - `DATABASE_URL`: `sqlite:///./analytics.db`
   - `SECRET_KEY`: (Create a secure random string)
   - `SEED_DEMO_DATA`: `true` (if you want demo data on first start)
   - `FRONTEND_ORIGIN`: Wait to set this until you have your Vercel frontend URL (e.g., `https://your-frontend-app.vercel.app`).
6. Click **Create Web Service**. 
7. Once deployed, copy your backend URL (e.g., `https://ai-bi-backend-xyz.onrender.com`).

#### 3. Deploy the Frontend on Vercel
1. Create a free account on [Vercel](https://vercel.com/).
2. In the Vercel Dashboard, click **Add New** -> **Project**.
3. Import the same GitHub repository.
4. In the **Root Directory** setting, click `Edit` and select `frontend`.
5. Vercel will automatically detect the Vite framework and setup the build commands (`npm run build`).
6. Open **Environment Variables** and add:
   - `VITE_API_BASE_URL`: Paste your Render backend URL here (e.g., `https://ai-bi-backend-xyz.onrender.com`).
7. Click **Deploy**.
8. Once deployed, copy your frontend URL.

#### 4. Finalize CORS Configuration
1. Go back to your Render Dashboard -> your backend service -> **Environment**.
2. Update the `FRONTEND_ORIGIN` variable with your Vercel URL (e.g., `https://your-frontend-app.vercel.app`). **This step is critical to prevent CORS errors**.
3. Restart the Render service so the new environment variable takes effect.

Your platform is now fully deployed for free!

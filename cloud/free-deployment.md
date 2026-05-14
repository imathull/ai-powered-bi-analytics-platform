# Free Deployment Plan

This guide outlines how to deploy the AI Powered BI Analytics Platform completely for free, using Vercel (for the Frontend) and Render (for the Backend).

## Target Services

| Service | Purpose | Cost |
| --- | --- | --- |
| **Vercel** | Host the React (Vite) frontend | Free Tier |
| **Render** | Host the FastAPI backend | Free Tier |
| **SQLite** | Local file-based database for the backend | Free |

> **Note**: Render's free tier spins down after 15 minutes of inactivity. When it spins back up, the local SQLite database (`analytics.db`) will be reset because the free tier uses ephemeral storage. If you need persistent data for free, we recommend creating a free PostgreSQL database on [Neon.tech](https://neon.tech/) and updating the `DATABASE_URL` environment variable.

## Step-by-Step Deployment Guide

### 1. Push Your Code to GitHub
1. Create a free account on [GitHub](https://github.com/).
2. Create a new repository and push this local project code to it.

### 2. Deploy the Backend on Render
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

### 3. Deploy the Frontend on Vercel
1. Create a free account on [Vercel](https://vercel.com/).
2. In the Vercel Dashboard, click **Add New** -> **Project**.
3. Import the same GitHub repository.
4. In the **Root Directory** setting, click `Edit` and select `frontend`.
5. Vercel will automatically detect the Vite framework and setup the build commands (`npm run build`).
6. Open **Environment Variables** and add:
   - `VITE_API_BASE_URL`: Paste your Render backend URL here (e.g., `https://ai-bi-backend-xyz.onrender.com`).
7. Click **Deploy**.
8. Once deployed, copy your frontend URL.

### 4. Finalize CORS Configuration
1. Go back to your Render Dashboard -> your backend service -> **Environment**.
2. Update the `FRONTEND_ORIGIN` variable with your Vercel URL (e.g., `https://your-frontend-app.vercel.app`). **This step is critical to prevent CORS errors**.
3. Restart the Render service so the new environment variable takes effect.

Your platform is now fully deployed for free!

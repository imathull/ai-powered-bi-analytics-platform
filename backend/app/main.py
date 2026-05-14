from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import routes_analytics, routes_auth, routes_integrations, routes_reports, routes_uploads
from app.core.config import settings
from app.core.database import SessionLocal, init_db
from app.services.seeder import seed_demo_data


app = FastAPI(title=settings.app_name, version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin, "http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_auth.router)
app.include_router(routes_uploads.router)
app.include_router(routes_analytics.router)
app.include_router(routes_reports.router)
app.include_router(routes_integrations.router)


@app.on_event("startup")
def on_startup() -> None:
    init_db()
    if settings.seed_demo_data:
        db = SessionLocal()
        try:
            seed_demo_data(db)
        finally:
            db.close()


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}


from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.core.config import STATIC_DIR
from app.routers import public, dashboard

app = FastAPI(
    title="MetricsHub Application",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url=None
)

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Include Routers
app.include_router(public.router)
app.include_router(dashboard.router)

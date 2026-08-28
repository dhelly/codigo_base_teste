from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.core.config import STATIC_DIR, TEMPLATES_DIR
from app.routers import public, dashboard

app = FastAPI(
    title="MetricsHub Application",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url=None
)

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Custom 404 Exception Handler returning styled HTML
@app.exception_handler(StarletteHTTPException)
async def custom_http_exception_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return templates.TemplateResponse(
            request=request,
            name="errors/404.html",
            context={},
            status_code=404
        )
    return HTMLResponse(content=str(exc.detail), status_code=exc.status_code)

# Include Routers
app.include_router(public.router)
app.include_router(dashboard.router)

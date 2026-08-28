from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.core.config import TEMPLATES_DIR
from app.services.metrics import get_dashboard_metrics

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

@router.get("", response_class=HTMLResponse)
@router.get("/", response_class=HTMLResponse)
async def dashboard_view(request: Request):
    metrics_data = get_dashboard_metrics()
    return templates.TemplateResponse(
        request=request,
        name="dashboard/index.html",
        context={
            "metrics": metrics_data,
            "user": {"name": "Administrador", "role": "Superuser", "email": "admin@metricshub.io"}
        }
    )

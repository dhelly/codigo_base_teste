from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.core.config import TEMPLATES_DIR

router = APIRouter(tags=["Public"])
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

@router.get("/", response_class=HTMLResponse)
async def public_landing(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="public/index.html",
        context={}
    )

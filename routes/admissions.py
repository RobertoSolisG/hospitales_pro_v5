from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select, Session
from database.session import engine
from models.models import Admission
from sqlalchemy.orm import selectinload
from utils.serializers import serialize_model

router = APIRouter(prefix='/admissions', tags=['admissions'])
templates = Jinja2Templates(directory='templates')

@router.get('/', response_class=HTMLResponse)
def list_admissions(request: Request = None):
    with Session(engine) as session:
        admissions = session.exec(select(Admission).options(selectinload(Admission.patient), selectinload(Admission.surgery))).all()
        data = [serialize_model(a.dict()) for a in admissions]
        return templates.TemplateResponse('admissions.html', {'request': request, 'admissions': data})

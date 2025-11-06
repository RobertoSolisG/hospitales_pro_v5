from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select, Session
from database.session import engine
from models.models import Doctor
from utils.serializers import serialize_model

router = APIRouter(prefix='/doctors', tags=['doctors'])
templates = Jinja2Templates(directory='templates')

@router.get('/', response_class=HTMLResponse)
def list_doctors(request: Request = None):
    with Session(engine) as session:
        doctors = session.exec(select(Doctor)).all()
        data = [serialize_model(d.dict()) for d in doctors]
        return templates.TemplateResponse('doctors.html', {'request': request, 'doctors': data})

@router.post('/create')
def create_doctor(nombre: str = Form(...), especialidad: str = Form(None)):
    with Session(engine) as session:
        d = Doctor(nombre=nombre, especialidad=especialidad)
        session.add(d); session.commit(); session.refresh(d)
        return RedirectResponse(url='/doctors/', status_code=303)

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select, Session
from database.session import engine
from models.models import Supply
from sqlalchemy.orm import selectinload
from utils.serializers import serialize_model

router = APIRouter(prefix='/supplies', tags=['supplies'])
templates = Jinja2Templates(directory='templates')

@router.get('/', response_class=HTMLResponse)
def list_supplies(request: Request = None):
    with Session(engine) as session:
        supplies = session.exec(select(Supply).options(selectinload(Supply.surgery))).all()
        data = [serialize_model(s.dict()) for s in supplies]
        return templates.TemplateResponse('supplies.html', {'request': request, 'supplies': data})

@router.post('/create')
def create_supply(nombre: str = Form(...), cantidad: int = Form(0), unidad: str = Form(None), surgery_id: int = Form(None)):
    with Session(engine) as session:
        sp = Supply(nombre=nombre, cantidad=cantidad, unidad=unidad, surgery_id=surgery_id)
        session.add(sp); session.commit(); session.refresh(sp)
        return RedirectResponse(url='/supplies/', status_code=303)

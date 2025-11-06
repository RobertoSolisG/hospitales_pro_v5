from fastapi import APIRouter, HTTPException, Form, Request
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select, Session
from database.session import engine
from models.models import Bed, Patient
from sqlalchemy.orm import selectinload
from utils.serializers import serialize_model

router = APIRouter(prefix='/beds', tags=['beds'])
templates = Jinja2Templates(directory='templates')

@router.get('/', response_class=HTMLResponse)
def list_beds(request: Request = None):
    with Session(engine) as session:
        beds = session.exec(select(Bed).options(selectinload(Bed.patient))).all()
        data = [serialize_model(b.dict()) for b in beds]
        return templates.TemplateResponse('beds.html', {'request': request, 'beds': data})

@router.post('/create')
def create_bed(codigo: str = Form(...), ubicacion: str = Form(None)):
    with Session(engine) as session:
        b = Bed(codigo=codigo, ubicacion=ubicacion)
        session.add(b); session.commit(); session.refresh(b)
        return RedirectResponse(url='/beds/', status_code=303)

@router.post('/assign')
def assign_bed(paciente_id: int = Form(...), bed_id: int = Form(...)):
    with Session(engine) as session:
        patient = session.get(Patient, paciente_id)
        bed = session.get(Bed, bed_id)
        if not patient or not bed:
            raise HTTPException(status_code=404, detail='Paciente o cama no encontrados')
        if bed.ocupada:
            raise HTTPException(status_code=400, detail='Cama ya ocupada')
        if patient.bed_id:
            old = session.get(Bed, patient.bed_id)
            if old:
                old.ocupada = False
                session.add(old)
        bed.ocupada = True
        patient.bed_id = bed.id
        session.add(bed); session.add(patient); session.commit(); session.refresh(patient)
        return JSONResponse(content=serialize_model(patient.dict()))

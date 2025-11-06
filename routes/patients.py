# routes/patients.py
from fastapi import APIRouter, HTTPException, Request, Form
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select, Session
from database import engine  # Corregido: usa 'from database import engine' en lugar de 'from database.session import engine'
from models.models import Patient
from sqlalchemy.orm import selectinload
from utils.serializers import serialize_model

router = APIRouter(prefix='/patients', tags=['patients'])
templates = Jinja2Templates(directory='templates')

@router.get('/', response_class=HTMLResponse)
def list_patients(request: Request = None):
    with Session(engine) as session:
        patients = session.exec(select(Patient).options(selectinload(Patient.admissions), selectinload(Patient.bed))).all()
        data = [serialize_model(p.dict()) for p in patients]
        return templates.TemplateResponse('patients.html', {'request': request, 'patients': data})

@router.post('/create')
def create_patient(nombre: str = Form(...), edad: int = Form(...), diagnostico: str = Form(...)):  # Corregido: usa campos que existen en el modelo Patient (nombre, edad, diagnostico); eliminé apellido y genero que no están en el modelo
    with Session(engine) as session:
        p = Patient(nombre=nombre, edad=edad, diagnostico=diagnostico)
        session.add(p); session.commit(); session.refresh(p)
        return RedirectResponse(url='/patients/', status_code=303)

@router.get('/{patient_id}', response_class=JSONResponse)
def get_patient(patient_id: int):
    with Session(engine) as session:
        p = session.get(Patient, patient_id)
        if not p:
            raise HTTPException(status_code=404, detail='Paciente no encontrado')
        return JSONResponse(content=serialize_model(p.dict()))
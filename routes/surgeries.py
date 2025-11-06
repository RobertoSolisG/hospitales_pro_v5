from fastapi import APIRouter, HTTPException, Form, Request
from fastapi.responses import JSONResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select, Session
from database.session import engine
from models.models import Surgery, Patient, Doctor, Admission
from sqlalchemy.orm import selectinload
from utils.serializers import serialize_model
from datetime import datetime

router = APIRouter(prefix='/surgeries', tags=['surgeries'])
templates = Jinja2Templates(directory='templates')

@router.get('/', response_class=HTMLResponse)
def list_surgeries(request: Request = None):
    with Session(engine) as session:
        surgeries = session.exec(select(Surgery).options(selectinload(Surgery.supplies), selectinload(Surgery.doctor))).all()
        data = [serialize_model(s.dict()) for s in surgeries]
        return templates.TemplateResponse('surgeries.html', {'request': request, 'surgeries': data})

@router.post('/create')
def create_surgery(nombre: str = Form(...), descripcion: str = Form(None), fecha_programada: str = Form(None), doctor_id: int = Form(None)):
    dt = datetime.fromisoformat(fecha_programada) if fecha_programada else None
    with Session(engine) as session:
        s = Surgery(nombre=nombre, descripcion=descripcion, fecha_programada=dt, doctor_id=doctor_id)
        session.add(s); session.commit(); session.refresh(s)
        return RedirectResponse(url='/surgeries/', status_code=303)

@router.post('/assign')
def assign_surgery(paciente_id: int = Form(...), surgery_id: int = Form(...), doctor_id: int = Form(None)):
    with Session(engine) as session:
        patient = session.get(Patient, paciente_id)
        surgery = session.get(Surgery, surgery_id)
        doctor = session.get(Doctor, doctor_id) if doctor_id else None
        if not patient or not surgery:
            raise HTTPException(status_code=404, detail='Paciente o cirugía no encontrados')
        adm = Admission(paciente_id=patient.id, ingreso=datetime.utcnow(), motivo='Asignación quirófano', surgery_id=surgery.id, doctor_id=doctor.id if doctor else surgery.doctor_id)
        session.add(adm)
        if doctor:
            surgery.doctor_id = doctor.id
            session.add(surgery)
        session.commit(); session.refresh(adm)
        return JSONResponse(content=serialize_model(adm.dict()))

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import select, Session
from database.session import engine
from models.models import Patient, Bed, Surgery, Supply
from sqlalchemy.orm import selectinload
from utils.serializers import serialize_model

router = APIRouter(tags=['views'])
templates = Jinja2Templates(directory='templates')

@router.get('/dashboard', response_class=HTMLResponse)
def dashboard(request: Request):
    with Session(engine) as session:
        beds = session.exec(select(Bed)).all()
        patients = session.exec(select(Patient)).all()
        surgeries = session.exec(select(Surgery).options(selectinload(Surgery.supplies))).all()
        supplies = session.exec(select(Supply)).all()
        total_beds = len(beds)
        occupied = len([b for b in beds if b.ocupada])
        data = {
            'total_beds': total_beds,
            'occupied': occupied,
            'available_beds': total_beds - occupied,
            'total_patients': len(patients),
            'surgeries_total': len(surgeries),
            'surgeries': [serialize_model(s.dict()) for s in surgeries],
            'supplies': [serialize_model(sp.dict()) for sp in supplies]
        }
        return templates.TemplateResponse('dashboard.html', {'request': request, 'stats': data})

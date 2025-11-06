from fastapi import APIRouter
from fastapi.responses import JSONResponse
from sqlmodel import select, Session
from database.session import engine
from models.models import Bed, Patient, Surgery, Supply

router = APIRouter()

@router.get('/api/stats')
def stats():
    with Session(engine) as session:
        beds = session.exec(select(Bed)).all()
        patients = session.exec(select(Patient)).all()
        surgeries = session.exec(select(Surgery)).all()
        supplies = session.exec(select(Supply)).all()
        total_beds = len(beds)
        occupied = len([b for b in beds if b.ocupada])
        supplies_summary = [{'nombre': s.nombre, 'cantidad': s.cantidad, 'unidad': s.unidad} for s in supplies]
        return JSONResponse(content={
            'total_beds': total_beds,
            'occupied': occupied,
            'available_beds': total_beds - occupied,
            'total_patients': len(patients),
            'surgeries_total': len(surgeries),
            'supplies': supplies_summary
        })

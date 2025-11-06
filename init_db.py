# init_db.py
from sqlmodel import Session
from models.models import Patient, Bed, Doctor, Surgery, OperatingRoom, Supply
from database import engine  # Ahora funciona con database/__init__.py
from datetime import datetime

print("Inicializando base de datos...")

with Session(engine) as session:
    # Doctores
    doctores = [
        Doctor(nombre="Dr. Ramírez", especialidad="Cardiología", turno="Mañana"),
        Doctor(nombre="Dra. Torres", especialidad="Cirugía general", turno="Tarde"),
        Doctor(nombre="Dr. Mendoza", especialidad="Neurología", turno="Noche"),
    ]
    session.add_all(doctores)

    # Camas
    camas = [
        Bed(numero="1", tipo="Individual", ocupada=False),  # Como str
        Bed(numero="2", tipo="Compartida", ocupada=False),  # Como str
        Bed(numero="3", tipo="UCI", ocupada=True),  # Como str
    ]
    session.add_all(camas)

    # Quirofanos
    quirofanos = [
        OperatingRoom(numero="1", tipo="Cardiología", disponible=True),  # Como str
        OperatingRoom(numero="2", tipo="General", disponible=True),  # Como str
    ]
    session.add_all(quirofanos)

    # Material quirúrgico
    insumos = [
        Supply(nombre="Guantes", tipo="Protección", cantidad=200),  # Agregado tipo
        Supply(nombre="Batas estériles", tipo="Protección", cantidad=100),  # Agregado tipo
        Supply(nombre="Gasas", tipo="Material", cantidad=500),  # Agregado tipo
    ]
    session.add_all(insumos)

    # Pacientes
    pacientes = [
        Patient(nombre="Juan Pérez", edad=45, diagnostico="Hipertensión arterial"),
        Patient(nombre="Ana López", edad=33, diagnostico="Apendicitis aguda"),
        Patient(nombre="Carlos Ruiz", edad=29, diagnostico="Fractura de tibia"),
    ]
    session.add_all(pacientes)

    # Cirugías
    cirugias = [
        Surgery(tipo="Bypass coronario", fecha=datetime.now(), duracion=120, doctor_id=1, patient_id=1, operating_room_id=1),  # Usando "tipo" en lugar de "nombre", agregado duracion
        Surgery(tipo="Apendicectomía", fecha=datetime.now(), duracion=60, doctor_id=2, patient_id=2, operating_room_id=2),  # Usando "tipo" en lugar de "nombre", agregado duracion
    ]
    session.add_all(cirugias)

    session.commit()

print("✅ Base de datos inicializada correctamente.")
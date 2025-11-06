# models.py
from datetime import datetime
from typing import List, Optional
from sqlmodel import SQLModel, Field, Relationship


# 🧍 Paciente
class Patient(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    edad: int
    diagnostico: str
    fecha_ingreso: datetime = Field(default_factory=datetime.utcnow)

    bed_id: Optional[int] = Field(default=None, foreign_key="bed.id")

    # Relaciones
    bed: Optional["Bed"] = Relationship(back_populates="patient", sa_relationship_kwargs={"lazy": "selectin"})
    surgeries: List["Surgery"] = Relationship(back_populates="patient", sa_relationship_kwargs={"lazy": "selectin"})
    admissions: List["Admission"] = Relationship(back_populates="patient", sa_relationship_kwargs={"lazy": "selectin"})  # Agregado: relación con Admission


# 🛏️ Cama
class Bed(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    numero: str
    tipo: str
    ocupada: bool = False

    # Relación 1-1 con Paciente
    patient: Optional[Patient] = Relationship(back_populates="bed", sa_relationship_kwargs={"lazy": "selectin"})


# 🩺 Doctor
class Doctor(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    especialidad: str
    turno: str

    # Relación 1-N con Cirugías
    surgeries: List["Surgery"] = Relationship(back_populates="doctor", sa_relationship_kwargs={"lazy": "selectin"})


# 🏥 Quirófano
class OperatingRoom(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    numero: str
    tipo: str
    disponible: bool = True

    # Relación 1-N con Cirugías
    surgeries: List["Surgery"] = Relationship(back_populates="operating_room", sa_relationship_kwargs={"lazy": "selectin"})


# 🩹 Cirugía
class Surgery(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tipo: str
    fecha: datetime = Field(default_factory=datetime.utcnow)
    duracion: int

    patient_id: Optional[int] = Field(default=None, foreign_key="patient.id")
    doctor_id: Optional[int] = Field(default=None, foreign_key="doctor.id")
    operating_room_id: Optional[int] = Field(default=None, foreign_key="operatingroom.id")

    # Relaciones bidireccionales
    patient: Optional[Patient] = Relationship(back_populates="surgeries", sa_relationship_kwargs={"lazy": "selectin"})
    doctor: Optional[Doctor] = Relationship(back_populates="surgeries", sa_relationship_kwargs={"lazy": "selectin"})
    operating_room: Optional[OperatingRoom] = Relationship(back_populates="surgeries", sa_relationship_kwargs={"lazy": "selectin"})


# 💊 Insumo quirúrgico
class Supply(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    tipo: str
    cantidad: int
    quirófano_id: Optional[int] = Field(default=None, foreign_key="operatingroom.id")

    # Relación con quirófano
    operating_room: Optional[OperatingRoom] = Relationship(sa_relationship_kwargs={"lazy": "selectin"})


# 🧾 Admisión hospitalaria
class Admission(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: Optional[int] = Field(default=None, foreign_key="patient.id")
    bed_id: Optional[int] = Field(default=None, foreign_key="bed.id")
    surgery_id: Optional[int] = Field(default=None, foreign_key="surgery.id")
    fecha_ingreso: datetime = Field(default_factory=datetime.utcnow)
    fecha_alta: Optional[datetime] = None

    # Relaciones
    patient: Optional[Patient] = Relationship(back_populates="admissions", sa_relationship_kwargs={"lazy": "selectin"})  # Agregado: relación con Patient
    bed: Optional[Bed] = Relationship(sa_relationship_kwargs={"lazy": "selectin"})  # Opcional, si necesitas
    surgery: Optional[Surgery] = Relationship(sa_relationship_kwargs={"lazy": "selectin"})  # Opcional, si necesitas
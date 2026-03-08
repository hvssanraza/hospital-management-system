from sqlalchemy import Column, Integer, String
from .database import Base
from sqlalchemy import ForeignKey, DateTime
from .database import Base
from datetime import datetime

class Prescription(Base):
    __tablename__ = "prescriptions"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    doctor_id = Column(Integer)  # You can link to doctors table later
    diagnosis = Column(String)
    medicines = Column(String)  # Comma-separated list of medicines
    tests = Column(String)      # Comma-separated list of lab tests
    created_at = Column(DateTime, default=datetime.utcnow)

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    gender = Column(String)
    phone = Column(String)
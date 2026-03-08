from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Patient

router = APIRouter()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create a new patient
@router.post("/patients")
def create_patient(name: str, age: int, gender: str, phone: str, db: Session = Depends(get_db)):
    patient = Patient(
        name=name,
        age=age,
        gender=gender,
        phone=phone
    )
    db.add(patient)
    db.commit()
    db.refresh(patient)
    return patient

# Fetch all patients
@router.get("/patients/all")
def get_patients(db: Session = Depends(get_db)):
    patients = db.query(Patient).all()  # fetch all records
    return patients
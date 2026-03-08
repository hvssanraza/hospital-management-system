from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Prescription
from ..utils.qr_generator import generate_qr

router = APIRouter()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create a prescription and generate QR code
@router.post("/prescriptions")
def create_prescription(
    request: Request,
    patient_id: int,
    doctor_id: int,
    diagnosis: str,
    medicines: str,
    tests: str,
    db: Session = Depends(get_db)
):
    # Save prescription in DB
    prescription = Prescription(
        patient_id=patient_id,
        doctor_id=doctor_id,
        diagnosis=diagnosis,
        medicines=medicines,
        tests=tests
    )

    db.add(prescription)
    db.commit()
    db.refresh(prescription)

    # Dynamic QR URL using request.base_url
    qr_url = f"{request.base_url}prescriptions/{prescription.id}/view"
    
    # Generate QR code image
    qr_path = generate_qr(qr_url, filename=f"prescription_{prescription.id}")

    return {
        "prescription_id": prescription.id,
        "patient_id": prescription.patient_id,
        "doctor_id": prescription.doctor_id,
        "diagnosis": prescription.diagnosis,
        "medicines": prescription.medicines.split(","),
        "tests": prescription.tests.split(","),
        "qr_code_path": qr_path,
        "qr_url": qr_url  # now dynamic!
    }

# Fetch a prescription by ID
@router.get("/prescriptions/{prescription_id}")
def get_prescription(prescription_id: int, db: Session = Depends(get_db)):
    prescription = db.query(Prescription).filter(Prescription.id == prescription_id).first()
    if not prescription:
        return {"error": "Prescription not found"}

    return {
        "prescription_id": prescription.id,
        "patient_id": prescription.patient_id,
        "doctor_id": prescription.doctor_id,
        "diagnosis": prescription.diagnosis,
        "medicines": prescription.medicines.split(","),
        "tests": prescription.tests.split(","),
        "created_at": prescription.created_at
    }
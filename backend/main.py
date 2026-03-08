# backend/main.py
from fastapi import FastAPI, Request, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from .database import engine, SessionLocal
from . import models
from .models import Prescription
from .routers import patients, prescriptions

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI()

# Mount QR code folder
app.mount("/qr_codes", StaticFiles(directory="qr_codes"), name="qr_codes")

# Jinja2 templates
templates = Jinja2Templates(directory="backend/templates")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Prescription HTML view
@app.get("/prescriptions/{prescription_id}/view", response_class=HTMLResponse)
def view_prescription(request: Request, prescription_id: int, db: Session = Depends(get_db)):
    prescription = db.query(Prescription).filter(Prescription.id == prescription_id).first()
    if not prescription:
        return HTMLResponse("<h1>Prescription not found</h1>", status_code=404)
    return templates.TemplateResponse("prescription.html", {"request": request, "prescription": prescription})

# Include routers
app.include_router(prescriptions.router)
app.include_router(patients.router)

# Home route
@app.get("/")
def home():
    return {"message": "Hospital API Running"}
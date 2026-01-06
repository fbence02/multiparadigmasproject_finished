from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import date, time
from .database import SessionLocal
from .services import create_appointment, list_appointments
from .models import Appointment


router = APIRouter()

class AppointmentIn(BaseModel):
    first_name: str
    last_name: str
    date: date
    time: time

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/book")
def book(appt: AppointmentIn, db: Session = Depends(get_db)):
    created = create_appointment(db, appt.first_name, appt.last_name, appt.date, appt.time)
    return created

@router.get("/appointments")
def all(db: Session = Depends(get_db)):
    return list_appointments(db)

@router.delete("/appointments")
def delete_all(db: Session = Depends(get_db)):
    db.query(Appointment).delete()
    db.commit()
    return {"Minden foglalás törölve. :)"}



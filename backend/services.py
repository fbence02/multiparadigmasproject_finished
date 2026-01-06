from datetime import datetime, timedelta, time
from sqlalchemy.orm import Session
from .models import Appointment


valid_time = [
    time(8,0), time(8,40), time(9,20), time(10,0),
    time(10,40), time(11,20), time(12,0), time(12,40),
    time(13,20), time(14,40), time(15,20), time(16,0),
    time(16,40)
]

def is_slot_valid(t):
    return t in valid_time

def create_appointment(db: Session, first, last, date, t):
    today = date.today()

    if first.strip() == "" and last.strip() == "":
        return "Nem adtál meg nevet!"
    if first.strip() == "":
        return "Nem adtál meg keresztnevet!"
    if last.strip() == "":
        return "Nem adtál meg vezetéknevet!"

    if date < today:
        return "Időutazó"

    if not is_slot_valid(t):
        return None

    exists = db.query(Appointment).filter(Appointment.date == date, Appointment.time == t).first()
    if exists:
        return "Az adott időpont már foglalt :(."

    appt = Appointment(first_name=first, last_name=last, date=date, time=t)
    db.add(appt)
    db.commit()
    db.refresh(appt)

    return f"Sikeres foglalás {last} {first} névre!"

def list_appointments(db: Session):
    appointments = db.query(Appointment).all()
    rows = []
    for a in appointments:
        rows.append({
            "Név": f"{a.last_name} {a.first_name}",
            "Dátum": a.date.strftime("%Y-%m-%d"),
            "Időpont": a.time.strftime("%H:%M")
        })
    return rows

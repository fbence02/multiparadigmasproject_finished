from .models import Appointment
from .database import SessionLocal
from datetime import date, time

def fill_appointments():
    db = SessionLocal()
    try:
        if db.query(Appointment).first():
            return

        data = [
            {"first_name": "Pál", "last_name": "Mitka", "date": date(2026,1,23), "time": time(16,0)},
            {"first_name": "Ádám", "last_name": "Kovács", "date": date(2026,1,24), "time": time(12,0)},
            {"first_name": "Ádám", "last_name": "Kováts", "date": date(2026,1,30), "time": time(12,40)},
        ]

        for i in data:
            db.add(Appointment(**i))

        db.commit()
    finally:
        db.close()

from datetime import date, time
from backend.services import create_appointment
from backend.database import SessionLocal, Base, engine

Base.metadata.create_all(bind=engine)

def test_double_booking():
    db = SessionLocal()
    create_appointment(db, "A", "B", date.today(), time(8, 0))
    second = create_appointment(db, "C", "D", date.today(), time(8, 0))
    assert second is None
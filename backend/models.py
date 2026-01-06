from sqlalchemy import Column, Integer, String, Date, Time
from .database import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)
    date = Column(Date)
    time = Column(Time)

    ""
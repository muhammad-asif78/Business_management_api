from sqlalchemy import Column, Integer, String, DateTime, Boolean
from app.core.database import Base
from datetime import datetime

class Attendance(Base):
    __tablename__ = "manager_attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String, nullable=False)
    date = Column(DateTime, nullable=False)
    check_in = Column(DateTime, nullable=True)
    check_out = Column(DateTime, nullable=True)
    is_present = Column(Boolean, default=True)
    notes = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


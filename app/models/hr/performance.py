from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base
from datetime import datetime

class Performance(Base):
    __tablename__ = "hr_performance"

    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String, nullable=False)
    review_period = Column(String, nullable=False)
    score = Column(Float, nullable=False)
    comments = Column(String, nullable=True)
    reviewed_at = Column(DateTime, default=datetime.utcnow)

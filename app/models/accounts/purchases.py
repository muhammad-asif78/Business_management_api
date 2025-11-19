from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base
from datetime import datetime

class Purchase(Base):
    __tablename__ = "accounts_purchases"

    id = Column(Integer, primary_key=True, index=True)
    purchase_number = Column(String, unique=True, nullable=False)
    supplier_name = Column(String, nullable=False)
    item_name = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    purchase_date = Column(DateTime, default=datetime.utcnow)
    payment_status = Column(String, default="pending", nullable=False)
    notes = Column(String, nullable=True)


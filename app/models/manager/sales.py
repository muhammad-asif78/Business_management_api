from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base
from datetime import datetime

class ManagerSales(Base):
    __tablename__ = "manager_sales"

    id = Column(Integer, primary_key=True, index=True)
    sales_person = Column(String, nullable=False)
    customer_name = Column(String, nullable=False)
    product_name = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    sale_date = Column(DateTime, default=datetime.utcnow)
    commission_rate = Column(Float, nullable=True)
    notes = Column(String, nullable=True)


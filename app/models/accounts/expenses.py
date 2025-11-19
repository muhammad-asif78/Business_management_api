from sqlalchemy import Column, Integer, String, Float, DateTime, Enum
from app.core.database import Base
from datetime import datetime
import enum

class ExpenseCategory(str, enum.Enum):
    office_supplies = "office_supplies"
    utilities = "utilities"
    travel = "travel"
    marketing = "marketing"
    maintenance = "maintenance"
    other = "other"

class Expense(Base):
    __tablename__ = "accounts_expenses"

    id = Column(Integer, primary_key=True, index=True)
    expense_number = Column(String, unique=True, nullable=False)
    category = Column(Enum(ExpenseCategory), nullable=False)
    description = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    vendor_name = Column(String, nullable=True)
    expense_date = Column(DateTime, default=datetime.utcnow)
    payment_status = Column(String, default="pending", nullable=False)
    receipt_path = Column(String, nullable=True)
    notes = Column(String, nullable=True)


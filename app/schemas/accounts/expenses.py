from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.accounts.expenses import ExpenseCategory

class ExpenseBase(BaseModel):
    expense_number: str
    category: ExpenseCategory
    description: str
    amount: float
    vendor_name: Optional[str] = None
    payment_status: str = "pending"
    receipt_path: Optional[str] = None
    notes: Optional[str] = None

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(BaseModel):
    category: Optional[ExpenseCategory] = None
    description: Optional[str] = None
    amount: Optional[float] = None
    vendor_name: Optional[str] = None
    payment_status: Optional[str] = None
    receipt_path: Optional[str] = None
    notes: Optional[str] = None

class ExpenseOut(ExpenseBase):
    id: int
    expense_date: datetime

    class Config:
        from_attributes = True


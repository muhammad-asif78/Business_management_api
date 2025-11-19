from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AccountSalesBase(BaseModel):
    invoice_number: str
    customer_name: str
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    tax_amount: float = 0.0
    payment_status: str = "pending"
    notes: Optional[str] = None

class AccountSalesCreate(AccountSalesBase):
    pass

class AccountSalesUpdate(BaseModel):
    customer_name: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    total_amount: Optional[float] = None
    tax_amount: Optional[float] = None
    payment_status: Optional[str] = None
    notes: Optional[str] = None

class AccountSalesOut(AccountSalesBase):
    id: int
    sale_date: datetime

    class Config:
        from_attributes = True


from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ManagerSalesBase(BaseModel):
    sales_person: str
    customer_name: str
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    commission_rate: Optional[float] = None
    notes: Optional[str] = None

class ManagerSalesCreate(ManagerSalesBase):
    pass

class ManagerSalesUpdate(BaseModel):
    sales_person: Optional[str] = None
    customer_name: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    total_amount: Optional[float] = None
    commission_rate: Optional[float] = None
    notes: Optional[str] = None

class ManagerSalesOut(ManagerSalesBase):
    id: int
    sale_date: datetime

    class Config:
        from_attributes = True


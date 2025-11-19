from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PurchaseBase(BaseModel):
    purchase_number: str
    supplier_name: str
    item_name: str
    quantity: int
    unit_price: float
    total_amount: float
    payment_status: str = "pending"
    notes: Optional[str] = None

class PurchaseCreate(PurchaseBase):
    pass

class PurchaseUpdate(BaseModel):
    supplier_name: Optional[str] = None
    item_name: Optional[str] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    total_amount: Optional[float] = None
    payment_status: Optional[str] = None
    notes: Optional[str] = None

class PurchaseOut(PurchaseBase):
    id: int
    purchase_date: datetime

    class Config:
        from_attributes = True


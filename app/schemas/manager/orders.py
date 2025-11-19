from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.manager.orders import OrderStatus

class OrderBase(BaseModel):
    order_number: str
    customer_name: str
    product_name: str
    quantity: int
    unit_price: float
    total_amount: float
    status: OrderStatus = OrderStatus.pending
    delivery_date: Optional[datetime] = None
    notes: Optional[str] = None

class OrderCreate(OrderBase):
    pass

class OrderUpdate(BaseModel):
    customer_name: Optional[str] = None
    product_name: Optional[str] = None
    quantity: Optional[int] = None
    unit_price: Optional[float] = None
    total_amount: Optional[float] = None
    status: Optional[OrderStatus] = None
    delivery_date: Optional[datetime] = None
    notes: Optional[str] = None

class OrderOut(OrderBase):
    id: int
    order_date: datetime

    class Config:
        from_attributes = True


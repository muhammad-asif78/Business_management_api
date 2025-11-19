from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AttendanceBase(BaseModel):
    employee_name: str
    date: datetime
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None
    is_present: bool = True
    notes: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceUpdate(BaseModel):
    employee_name: Optional[str] = None
    date: Optional[datetime] = None
    check_in: Optional[datetime] = None
    check_out: Optional[datetime] = None
    is_present: Optional[bool] = None
    notes: Optional[str] = None

class AttendanceOut(AttendanceBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


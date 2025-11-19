from pydantic import BaseModel
from datetime import datetime

class PerformanceBase(BaseModel):
    employee_name: str
    review_period: str
    score: float
    comments: str | None = None

class PerformanceCreate(PerformanceBase):
    pass

class PerformanceUpdate(PerformanceBase):
    pass

class PerformanceOut(PerformanceBase):
    id: int
    reviewed_at: datetime

    class Config:
        from_attributes = True

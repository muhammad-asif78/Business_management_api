from pydantic import BaseModel
from datetime import datetime

class PolicyBase(BaseModel):
    title: str
    description: str | None = None
    effective_date: datetime

class PolicyCreate(PolicyBase):
    pass

class PolicyUpdate(PolicyBase):
    pass

class PolicyOut(PolicyBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

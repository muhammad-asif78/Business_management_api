from pydantic import BaseModel

class HREmployeeBase(BaseModel):
    name: str
    email: str
    position: str

class HREmployeeCreate(HREmployeeBase):
    pass

class HREmployeeUpdate(HREmployeeBase):
    pass

class HREmployeeOut(HREmployeeBase):
    id: int
    class Config:
        from_attributes = True

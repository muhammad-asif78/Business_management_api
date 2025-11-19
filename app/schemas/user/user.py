# app/schemas/user/user.py
from pydantic import BaseModel, EmailStr
from app.models.user.user import UserRole


class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: UserRole


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    role: UserRole | None = None
    password: str | None = None


class AssignRoleRequest(BaseModel):
    role: UserRole


class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True

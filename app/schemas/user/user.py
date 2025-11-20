# app/schemas/user/user.py
from pydantic import BaseModel, EmailStr, Field
from app.schemas.roles.role import RoleResponse
from typing import Optional


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    password: str
    role_id: Optional[int] = Field(
        None,
        description="Role ID - Use GET /api/v1/user/roles-options to get available roles",
        examples=[1, 2, 3, 4, 5]
    )


class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    role_id: int | None = None
    password: str | None = None


class UserResponse(UserBase):
    id: int
    role_id: int | None = None
    role: RoleResponse | None = None

    class Config:
        from_attributes = True

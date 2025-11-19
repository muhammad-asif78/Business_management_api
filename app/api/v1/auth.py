# app/api/v1/auth.py
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from app.models.user.user import UserRole, User
from app.core.database import get_db
from app.core.security import hash_password, verify_password, create_access_token
from app.dependencies.auth import get_current_user

router = APIRouter(tags=["Authentication"])

# ----------------- Pydantic models -----------------
class RegisterRequest(BaseModel):
    email: str
    password: str
    role: UserRole
    name: Optional[str] = None

    @classmethod
    def __get_validators__(cls):
        yield cls.validate_role

    @classmethod
    def validate_role(cls, values):
        if isinstance(values, str):
            values = values.lower()  # convert to lowercase
        if values not in UserRole.__members__:
            raise ValueError(f"Role must be one of {list(UserRole.__members__.keys())}")
        return UserRole[values]


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ----------------- Endpoints -----------------
@router.post("/register")
def register_user(req: RegisterRequest, db: Session = Depends(get_db)):
    exists = db.query(User).filter(User.email == req.email).first()
    if exists:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Generate name from email if not provided
    name = req.name
    if not name:
        # Extract username part from email (before @)
        name = req.email.split("@")[0]

    new_user = User(
        name=name,
        email=req.email,
        hashed_password=hash_password(req.password),
        role=req.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered", "user_id": new_user.id}


@router.post("/token", response_model=TokenResponse)
def login(req: RegisterRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "id": user.id,
        "email": user.email,
        "role": user.role.value
    })
    return {"access_token": token, "token_type": "bearer"}


# ----------------- Endpoint for current user -----------------
@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role.value,
    }

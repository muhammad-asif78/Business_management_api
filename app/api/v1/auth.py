# app/api/v1/auth.py
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from typing import Optional, List
from app.models.user.user import User
from app.models.roles.role import Role
from app.core.database import get_db
from app.core.security import hash_password, verify_password, create_access_token
from app.dependencies.auth import get_current_user
from app.schemas.roles.role import RoleOut

router = APIRouter(tags=["Authentication"])

# ----------------- Pydantic models -----------------
class RegisterRequest(BaseModel):
    email: str
    password: str
    role_id: Optional[int] = Field(
        None,
        description="Role ID - Use GET /api/v1/auth/roles-options to get available roles",
        examples=[1, 2, 3, 4, 5]
    )
    name: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "securepassword123",
                "role_id": 1,
                "name": "John Doe"
            }
        }


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ----------------- Endpoints -----------------
@router.get("/roles-options", response_model=List[RoleOut])
def get_roles_options(db: Session = Depends(get_db)):
    """
    Get all available roles for registration dropdown.
    Public endpoint - no authentication required.
    Returns list of roles with id, name, and description for frontend dropdown.
    """
    roles = db.query(Role).all()
    return roles


@router.post("/register")
def register_user(req: RegisterRequest, db: Session = Depends(get_db)):
    # Check if email already exists
    exists = db.query(User).filter(User.email == req.email).first()
    if exists:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Validate role_id if provided
    role_id = req.role_id
    if role_id:
        role = db.query(Role).filter(Role.id == role_id).first()
        if not role:
            raise HTTPException(status_code=400, detail=f"Role with id {role_id} not found")
    else:
        role_id = None  # If no role provided, store null

    # Use name from request or generate from email
    name = req.name or req.email.split("@")[0]

    # Create user
    new_user = User(
        email=req.email,
        name=name,
        hashed_password=hash_password(req.password),
        role_id=role_id
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "message": "User registered successfully",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email,
            "role_id": new_user.role_id,
            "role": new_user.role.name if new_user.role else None
        }
    }


@router.post("/token", response_model=TokenResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    """
    Login endpoint - only requires email and password.
    Returns JWT token for authenticated requests.
    """
    user = db.query(User).filter(User.email == req.email).first()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Get role name for token
    role_name = user.role.name if user.role else None
    
    token = create_access_token({
        "id": user.id,
        "email": user.email,
        "role": role_name
    })
    return {"access_token": token, "token_type": "bearer"}


# ----------------- Endpoint for current user -----------------
@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role.name if current_user.role else None,
        "role_id": current_user.role_id
    }

# app/api/v1/roles_init.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.roles.role import Role

router = APIRouter(prefix="/roles-init", tags=["Roles Initialization"])


@router.post("/")
def init_roles(db: Session = Depends(get_db)):
    """
    Initialize default roles if they don't exist.
    Public endpoint - can be called to seed initial roles.
    """
    default_roles = [
        {"name": "admin", "description": "Administrator with full access to all modules"},
        {"name": "hr", "description": "Human Resources role - access to HR modules only"},
        {"name": "manager", "description": "Manager role - access to manager modules only"},
        {"name": "accounts", "description": "Accounts role - access to accounts modules only"},
        {"name": "user", "description": "Regular user role - limited access"}
    ]

    created = []
    existing = []

    for r in default_roles:
        exists = db.query(Role).filter(Role.name == r["name"]).first()
        if not exists:
            role = Role(name=r["name"], description=r["description"])
            db.add(role)
            created.append(r["name"])
        else:
            existing.append(r["name"])

    db.commit()

    return {
        "message": "Roles initialization completed",
        "created_roles": created,
        "existing_roles": existing,
        "total_roles": len(created) + len(existing)
    }


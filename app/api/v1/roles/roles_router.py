from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.roles.role import Role

router = APIRouter(prefix="/roles", tags=["Roles"])

# Get all roles
@router.get("/")
def get_roles(db: Session = Depends(get_db)):
    roles = db.query(Role).all()
    return [{"id": r.id, "name": r.name, "description": r.description} for r in roles]

# Create role
@router.post("/")
def create_role(name: str, description: str = None, db: Session = Depends(get_db)):
    if db.query(Role).filter(Role.name == name).first():
        raise HTTPException(status_code=400, detail="Role already exists")
    role = Role(name=name, description=description)
    db.add(role)
    db.commit()
    db.refresh(role)
    return {"id": role.id, "name": role.name, "description": role.description}

# Update role
@router.put("/{role_id}")
def update_role(role_id: int, name: str = None, description: str = None, db: Session = Depends(get_db)):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    if name:
        role.name = name
    if description:
        role.description = description
    db.commit()
    return {"id": role.id, "name": role.name, "description": role.description}

# Delete role
@router.delete("/{role_id}")
def delete_role(role_id: int, db: Session = Depends(get_db)):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    db.delete(role)
    db.commit()
    return {"detail": "Role deleted"}

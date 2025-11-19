from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.auth import get_current_user
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.hr.policies import PolicyCreate, PolicyUpdate, PolicyOut
from app.services.hr.policies_service import create_policy, get_policies, get_policy, update_policy, delete_policy

router = APIRouter(prefix="/hr/policies", tags=["HR Policies"])

@router.post("/", response_model=PolicyOut)
def add_policy(
    policy: PolicyCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    return create_policy(db, policy)

@router.get("/", response_model=list[PolicyOut])
def list_policies(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    return get_policies(db)

@router.get("/{policy_id}", response_model=PolicyOut)
def get_single_policy(
    policy_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    policy = get_policy(db, policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return policy

@router.put("/{policy_id}", response_model=PolicyOut)
def update_single_policy(
    policy_id: int,
    policy: PolicyUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    updated = update_policy(db, policy_id, policy)
    if not updated:
        raise HTTPException(status_code=404, detail="Policy not found")
    return updated

@router.delete("/{policy_id}")
def remove_policy(
    policy_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    deleted = delete_policy(db, policy_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Policy not found")
    return deleted

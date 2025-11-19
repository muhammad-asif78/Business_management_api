from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.accounts.purchases import PurchaseCreate, PurchaseUpdate, PurchaseOut
from app.services.accounts.purchases_service import (
    create_purchase,
    get_purchases,
    get_purchase,
    update_purchase,
    delete_purchase
)

router = APIRouter()

@router.post("/", response_model=PurchaseOut)
def add_purchase(
    purchase: PurchaseCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    return create_purchase(db, purchase)

@router.get("/", response_model=list[PurchaseOut])
def list_purchases(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    return get_purchases(db)

@router.get("/{purchase_id}", response_model=PurchaseOut)
def get_single_purchase(
    purchase_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    purchase = get_purchase(db, purchase_id)
    if not purchase:
        raise HTTPException(status_code=404, detail="Purchase not found")
    return purchase

@router.put("/{purchase_id}", response_model=PurchaseOut)
def update_single_purchase(
    purchase_id: int,
    purchase: PurchaseUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    updated = update_purchase(db, purchase_id, purchase)
    if not updated:
        raise HTTPException(status_code=404, detail="Purchase not found")
    return updated

@router.delete("/{purchase_id}")
def remove_purchase(
    purchase_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    deleted = delete_purchase(db, purchase_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Purchase not found")
    return deleted


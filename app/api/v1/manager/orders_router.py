from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.manager.orders import OrderCreate, OrderUpdate, OrderOut
from app.services.manager.orders_service import (
    create_order,
    get_orders,
    get_order,
    update_order,
    delete_order
)

router = APIRouter()

@router.post("/", response_model=OrderOut)
def add_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    return create_order(db, order)

@router.get("/", response_model=list[OrderOut])
def list_orders(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    return get_orders(db)

@router.get("/{order_id}", response_model=OrderOut)
def get_single_order(
    order_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    order = get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.put("/{order_id}", response_model=OrderOut)
def update_single_order(
    order_id: int,
    order: OrderUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    updated = update_order(db, order_id, order)
    if not updated:
        raise HTTPException(status_code=404, detail="Order not found")
    return updated

@router.delete("/{order_id}")
def remove_order(
    order_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    deleted = delete_order(db, order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Order not found")
    return deleted


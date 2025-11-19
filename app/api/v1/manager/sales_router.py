from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.manager.sales import ManagerSalesCreate, ManagerSalesUpdate, ManagerSalesOut
from app.services.manager.sales_service import (
    create_sale,
    get_sales,
    get_sale,
    update_sale,
    delete_sale
)

router = APIRouter()

@router.post("/", response_model=ManagerSalesOut)
def add_sale(
    sale: ManagerSalesCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    return create_sale(db, sale)

@router.get("/", response_model=list[ManagerSalesOut])
def list_sales(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    return get_sales(db)

@router.get("/{sale_id}", response_model=ManagerSalesOut)
def get_single_sale(
    sale_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    sale = get_sale(db, sale_id)
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")
    return sale

@router.put("/{sale_id}", response_model=ManagerSalesOut)
def update_single_sale(
    sale_id: int,
    sale: ManagerSalesUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    updated = update_sale(db, sale_id, sale)
    if not updated:
        raise HTTPException(status_code=404, detail="Sale not found")
    return updated

@router.delete("/{sale_id}")
def remove_sale(
    sale_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    deleted = delete_sale(db, sale_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Sale not found")
    return deleted


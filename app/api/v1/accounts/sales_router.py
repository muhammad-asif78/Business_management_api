from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.accounts.sales import AccountSalesCreate, AccountSalesUpdate, AccountSalesOut
from app.services.accounts.sales_service import (
    create_sale,
    get_sales,
    get_sale,
    update_sale,
    delete_sale
)

router = APIRouter()

@router.post("/", response_model=AccountSalesOut)
def add_sale(
    sale: AccountSalesCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    return create_sale(db, sale)

@router.get("/", response_model=list[AccountSalesOut])
def list_sales(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    return get_sales(db)

@router.get("/{sale_id}", response_model=AccountSalesOut)
def get_single_sale(
    sale_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    sale = get_sale(db, sale_id)
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")
    return sale

@router.put("/{sale_id}", response_model=AccountSalesOut)
def update_single_sale(
    sale_id: int,
    sale: AccountSalesUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    updated = update_sale(db, sale_id, sale)
    if not updated:
        raise HTTPException(status_code=404, detail="Sale not found")
    return updated

@router.delete("/{sale_id}")
def remove_sale(
    sale_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    deleted = delete_sale(db, sale_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Sale not found")
    return deleted


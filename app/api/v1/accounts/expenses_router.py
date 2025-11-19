from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.accounts.expenses import ExpenseCreate, ExpenseUpdate, ExpenseOut
from app.services.accounts.expenses_service import (
    create_expense,
    get_expenses,
    get_expense,
    update_expense,
    delete_expense
)

router = APIRouter()

@router.post("/", response_model=ExpenseOut)
def add_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    return create_expense(db, expense)

@router.get("/", response_model=list[ExpenseOut])
def list_expenses(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    return get_expenses(db)

@router.get("/{expense_id}", response_model=ExpenseOut)
def get_single_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    expense = get_expense(db, expense_id)
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense

@router.put("/{expense_id}", response_model=ExpenseOut)
def update_single_expense(
    expense_id: int,
    expense: ExpenseUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    updated = update_expense(db, expense_id, expense)
    if not updated:
        raise HTTPException(status_code=404, detail="Expense not found")
    return updated

@router.delete("/{expense_id}")
def remove_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "accounts"]))
):
    deleted = delete_expense(db, expense_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Expense not found")
    return deleted


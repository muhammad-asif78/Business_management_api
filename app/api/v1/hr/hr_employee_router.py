from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.schemas.hr.hr_employee import HREmployeeCreate, HREmployeeUpdate, HREmployeeOut
from app.services.hr.hr_employee_service import (
    create_hr_employee,
    get_hr_employees,
    get_hr_employee,
    update_hr_employee,
    delete_hr_employee
)
from app.core.database import get_db

router = APIRouter()  # <--- No prefix here, handled by __init__.py

@router.post("/", response_model=HREmployeeOut)
def create_employee(employee: HREmployeeCreate, db: Session = Depends(get_db), user=Depends(require_role(["admin", "hr"]))):
    return create_hr_employee(db, employee)

@router.get("/", response_model=list[HREmployeeOut])
def list_employees(db: Session = Depends(get_db), user=Depends(require_role(["admin", "hr"]))):
    return get_hr_employees(db)

@router.get("/{employee_id}", response_model=HREmployeeOut)
def get_employee(employee_id: int, db: Session = Depends(get_db), user=Depends(require_role(["admin", "hr"]))):
    employee = get_hr_employee(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

@router.put("/{employee_id}", response_model=HREmployeeOut)
def update_employee(employee_id: int, employee: HREmployeeUpdate, db: Session = Depends(get_db), user=Depends(require_role(["admin", "hr"]))):
    updated = update_hr_employee(db, employee_id, employee)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated

@router.delete("/{employee_id}")
def remove_employee(employee_id: int, db: Session = Depends(get_db), user=Depends(require_role(["admin", "hr"]))):
    deleted = delete_hr_employee(db, employee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return deleted

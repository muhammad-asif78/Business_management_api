from sqlalchemy.orm import Session
from app.models.hr.hr_employee import HREmployee
from app.schemas.hr.hr_employee import HREmployeeCreate, HREmployeeUpdate

def create_hr_employee(db: Session, employee: HREmployeeCreate):
    db_employee = HREmployee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

def get_hr_employees(db: Session):
    return db.query(HREmployee).all()

def get_hr_employee(db: Session, employee_id: int):
    return db.query(HREmployee).filter(HREmployee.id == employee_id).first()

def update_hr_employee(db: Session, employee_id: int, data: HREmployeeUpdate):
    employee = db.query(HREmployee).filter(HREmployee.id == employee_id).first()
    if not employee:
        return None
    for key, value in data.dict().items():
        setattr(employee, key, value)
    db.commit()
    db.refresh(employee)
    return employee

def delete_hr_employee(db: Session, employee_id: int):
    employee = db.query(HREmployee).filter(HREmployee.id == employee_id).first()
    if not employee:
        return None
    db.delete(employee)
    db.commit()
    return {"message": "Employee deleted successfully"}

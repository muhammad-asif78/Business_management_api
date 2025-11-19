from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.manager.attendance import AttendanceCreate, AttendanceUpdate, AttendanceOut
from app.services.manager.attendance import (
    create_attendance,
    get_attendances,
    get_attendance,
    update_attendance,
    delete_attendance
)

router = APIRouter()

@router.post("/", response_model=AttendanceOut)
def add_attendance(
    attendance: AttendanceCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    return create_attendance(db, attendance)

@router.get("/", response_model=list[AttendanceOut])
def list_attendances(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    return get_attendances(db)

@router.get("/{attendance_id}", response_model=AttendanceOut)
def get_single_attendance(
    attendance_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    attendance = get_attendance(db, attendance_id)
    if not attendance:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return attendance

@router.put("/{attendance_id}", response_model=AttendanceOut)
def update_single_attendance(
    attendance_id: int,
    attendance: AttendanceUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    updated = update_attendance(db, attendance_id, attendance)
    if not updated:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return updated

@router.delete("/{attendance_id}")
def remove_attendance(
    attendance_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "manager"]))
):
    deleted = delete_attendance(db, attendance_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return deleted


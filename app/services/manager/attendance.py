from sqlalchemy.orm import Session
from app.models.manager.attendance import Attendance
from app.schemas.manager.attendance import AttendanceCreate, AttendanceUpdate

def create_attendance(db: Session, attendance: AttendanceCreate):
    db_attendance = Attendance(**attendance.dict())
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance

def get_attendances(db: Session):
    return db.query(Attendance).all()

def get_attendance(db: Session, attendance_id: int):
    return db.query(Attendance).filter(Attendance.id == attendance_id).first()

def update_attendance(db: Session, attendance_id: int, data: AttendanceUpdate):
    attendance = db.query(Attendance).filter(Attendance.id == attendance_id).first()
    if not attendance:
        return None
    update_data = data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(attendance, key, value)
    db.commit()
    db.refresh(attendance)
    return attendance

def delete_attendance(db: Session, attendance_id: int):
    attendance = db.query(Attendance).filter(Attendance.id == attendance_id).first()
    if not attendance:
        return None
    db.delete(attendance)
    db.commit()
    return {"message": "Attendance record deleted successfully"}


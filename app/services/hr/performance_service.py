from sqlalchemy.orm import Session
from app.models.hr.performance import Performance
from app.schemas.hr.performance import PerformanceCreate, PerformanceUpdate

def create_performance(db: Session, performance: PerformanceCreate):
    db_perf = Performance(**performance.dict())
    db.add(db_perf)
    db.commit()
    db.refresh(db_perf)
    return db_perf

def get_performances(db: Session):
    return db.query(Performance).all()

def get_performance(db: Session, perf_id: int):
    return db.query(Performance).filter(Performance.id == perf_id).first()

def update_performance(db: Session, perf_id: int, data: PerformanceUpdate):
    perf = db.query(Performance).filter(Performance.id == perf_id).first()
    if not perf:
        return None
    for key, value in data.dict().items():
        setattr(perf, key, value)
    db.commit()
    db.refresh(perf)
    return perf

def delete_performance(db: Session, perf_id: int):
    perf = db.query(Performance).filter(Performance.id == perf_id).first()
    if not perf:
        return None
    db.delete(perf)
    db.commit()
    return {"message": "Performance record deleted successfully"}

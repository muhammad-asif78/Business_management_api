from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.auth import get_current_user
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.hr.performance import PerformanceCreate, PerformanceUpdate, PerformanceOut
from app.services.hr.performance_service import create_performance, get_performances, get_performance, update_performance, delete_performance

router = APIRouter(prefix="/hr/performance", tags=["HR Performance"])

@router.post("/", response_model=PerformanceOut)
def add_performance(
    performance: PerformanceCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    return create_performance(db, performance)

@router.get("/", response_model=list[PerformanceOut])
def list_performances(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    return get_performances(db)

@router.get("/{perf_id}", response_model=PerformanceOut)
def get_single_performance(
    perf_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    perf = get_performance(db, perf_id)
    if not perf:
        raise HTTPException(status_code=404, detail="Performance record not found")
    return perf

@router.put("/{perf_id}", response_model=PerformanceOut)
def update_single_performance(
    perf_id: int,
    performance: PerformanceUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    updated = update_performance(db, perf_id, performance)
    if not updated:
        raise HTTPException(status_code=404, detail="Performance record not found")
    return updated

@router.delete("/{perf_id}")
def remove_performance(
    perf_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    deleted = delete_performance(db, perf_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Performance record not found")
    return deleted

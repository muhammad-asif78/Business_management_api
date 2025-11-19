from sqlalchemy.orm import Session
from app.models.hr.policies import Policy
from app.schemas.hr.policies import PolicyCreate, PolicyUpdate

def create_policy(db: Session, policy: PolicyCreate):
    db_policy = Policy(**policy.dict())
    db.add(db_policy)
    db.commit()
    db.refresh(db_policy)
    return db_policy

def get_policies(db: Session):
    return db.query(Policy).all()

def get_policy(db: Session, policy_id: int):
    return db.query(Policy).filter(Policy.id == policy_id).first()

def update_policy(db: Session, policy_id: int, data: PolicyUpdate):
    policy = db.query(Policy).filter(Policy.id == policy_id).first()
    if not policy:
        return None
    for key, value in data.dict().items():
        setattr(policy, key, value)
    db.commit()
    db.refresh(policy)
    return policy

def delete_policy(db: Session, policy_id: int):
    policy = db.query(Policy).filter(Policy.id == policy_id).first()
    if not policy:
        return None
    db.delete(policy)
    db.commit()
    return {"message": "Policy deleted successfully"}

from sqlalchemy.orm import Session
from app.models.accounts.purchases import Purchase
from app.schemas.accounts.purchases import PurchaseCreate, PurchaseUpdate

def create_purchase(db: Session, purchase: PurchaseCreate):
    db_purchase = Purchase(**purchase.dict())
    db.add(db_purchase)
    db.commit()
    db.refresh(db_purchase)
    return db_purchase

def get_purchases(db: Session):
    return db.query(Purchase).all()

def get_purchase(db: Session, purchase_id: int):
    return db.query(Purchase).filter(Purchase.id == purchase_id).first()

def update_purchase(db: Session, purchase_id: int, data: PurchaseUpdate):
    purchase = db.query(Purchase).filter(Purchase.id == purchase_id).first()
    if not purchase:
        return None
    update_data = data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(purchase, key, value)
    db.commit()
    db.refresh(purchase)
    return purchase

def delete_purchase(db: Session, purchase_id: int):
    purchase = db.query(Purchase).filter(Purchase.id == purchase_id).first()
    if not purchase:
        return None
    db.delete(purchase)
    db.commit()
    return {"message": "Purchase deleted successfully"}


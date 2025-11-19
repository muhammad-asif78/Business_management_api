from sqlalchemy.orm import Session
from app.models.manager.sales import ManagerSales
from app.schemas.manager.sales import ManagerSalesCreate, ManagerSalesUpdate

def create_sale(db: Session, sale: ManagerSalesCreate):
    db_sale = ManagerSales(**sale.dict())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

def get_sales(db: Session):
    return db.query(ManagerSales).all()

def get_sale(db: Session, sale_id: int):
    return db.query(ManagerSales).filter(ManagerSales.id == sale_id).first()

def update_sale(db: Session, sale_id: int, data: ManagerSalesUpdate):
    sale = db.query(ManagerSales).filter(ManagerSales.id == sale_id).first()
    if not sale:
        return None
    update_data = data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(sale, key, value)
    db.commit()
    db.refresh(sale)
    return sale

def delete_sale(db: Session, sale_id: int):
    sale = db.query(ManagerSales).filter(ManagerSales.id == sale_id).first()
    if not sale:
        return None
    db.delete(sale)
    db.commit()
    return {"message": "Sale deleted successfully"}


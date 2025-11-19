from sqlalchemy.orm import Session
from app.models.accounts.sales import AccountSales
from app.schemas.accounts.sales import AccountSalesCreate, AccountSalesUpdate

def create_sale(db: Session, sale: AccountSalesCreate):
    db_sale = AccountSales(**sale.dict())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

def get_sales(db: Session):
    return db.query(AccountSales).all()

def get_sale(db: Session, sale_id: int):
    return db.query(AccountSales).filter(AccountSales.id == sale_id).first()

def update_sale(db: Session, sale_id: int, data: AccountSalesUpdate):
    sale = db.query(AccountSales).filter(AccountSales.id == sale_id).first()
    if not sale:
        return None
    update_data = data.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(sale, key, value)
    db.commit()
    db.refresh(sale)
    return sale

def delete_sale(db: Session, sale_id: int):
    sale = db.query(AccountSales).filter(AccountSales.id == sale_id).first()
    if not sale:
        return None
    db.delete(sale)
    db.commit()
    return {"message": "Sale deleted successfully"}


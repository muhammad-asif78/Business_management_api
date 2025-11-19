from sqlalchemy.orm import Session
from app.models.hr.documents import Document
from app.schemas.hr.documents import DocumentCreate, DocumentUpdate

def create_document(db: Session, doc: DocumentCreate):
    db_doc = Document(**doc.dict())
    db.add(db_doc)
    db.commit()
    db.refresh(db_doc)
    return db_doc

def get_documents(db: Session):
    return db.query(Document).all()

def get_document(db: Session, doc_id: int):
    return db.query(Document).filter(Document.id == doc_id).first()

def update_document(db: Session, doc_id: int, data: DocumentUpdate):
    doc = db.query(Document).filter(Document.id == doc_id).first()
    if not doc:
        return None
    for key, value in data.dict().items():
        setattr(doc, key, value)
    db.commit()
    db.refresh(doc)
    return doc

def delete_document(db: Session, doc_id: int):
    doc = db.query(Document).filter(Document.id == doc_id).first()
    if not doc:
        return None
    db.delete(doc)
    db.commit()
    return {"message": "Document deleted successfully"}

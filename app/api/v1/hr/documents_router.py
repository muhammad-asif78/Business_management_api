from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies.roles import require_role
from app.core.database import get_db
from app.schemas.hr.documents import DocumentCreate, DocumentUpdate, DocumentOut
from app.services.hr.documents_service import create_document, get_documents, get_document, update_document, delete_document

router = APIRouter(prefix="/hr/documents", tags=["HR Documents"])

@router.post("/", response_model=DocumentOut)
def add_document(
    doc: DocumentCreate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    return create_document(db, doc)

@router.get("/", response_model=list[DocumentOut])
def list_documents(
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    return get_documents(db)

@router.get("/{doc_id}", response_model=DocumentOut)
def get_single_document(
    doc_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    doc = get_document(db, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@router.put("/{doc_id}", response_model=DocumentOut)
def update_single_document(
    doc_id: int,
    doc: DocumentUpdate,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    updated = update_document(db, doc_id, doc)
    if not updated:
        raise HTTPException(status_code=404, detail="Document not found")
    return updated

@router.delete("/{doc_id}")
def remove_document(
    doc_id: int,
    db: Session = Depends(get_db),
    user=Depends(require_role(["admin", "hr"]))
):
    deleted = delete_document(db, doc_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Document not found")
    return deleted

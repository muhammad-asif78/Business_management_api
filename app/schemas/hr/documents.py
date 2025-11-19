from pydantic import BaseModel
from datetime import datetime

class DocumentBase(BaseModel):
    title: str
    description: str | None = None
    file_path: str

class DocumentCreate(DocumentBase):
    pass

class DocumentUpdate(DocumentBase):
    pass

class DocumentOut(DocumentBase):
    id: int
    uploaded_at: datetime

    class Config:
        from_attributes = True

from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.document import PropertyDocument
from app.services.pdf_reader import extract_text_from_pdf
from app.dependencies.admin_auth import get_current_admin

router = APIRouter(
    prefix="/admin/documents",
    tags=["Admin Documents"]
)

@router.post("/property/{property_id}")
def upload_document(
    property_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    content = extract_text_from_pdf(file.file)

    doc = PropertyDocument(
        property_id=property_id,
        document_type=file.filename,
        content=content
    )

    db.add(doc)
    db.commit()

    return {"message": "Document uploaded"}

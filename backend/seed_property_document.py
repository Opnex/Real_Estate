from datetime import datetime
from app.database import SessionLocal
from app.models.document import PropertyDocument
from app.services.pdf_reader import extract_text_from_pdf

DOCUMENTS = [
    {
        "property_id": 1,
        "path": "documents/ijebu_ode_property.pdf",
        "type": "legal_documents"
    },
    {
        "property_id": 2,
        "path": "documents/ikorodu_property_documents.pdf",
        "type": "land_documents"
    },
    {
        "property_id": 3,
        "path": "documents/oyo_property_documents.pdf",
        "type": "commercial_documents"
    },
    {
        "property_id": 4,
        "path": "documents/ogun_state_land_documents.pdf",
        "type": "land_documents"
    },
]

def seed_documents():
    db = SessionLocal()

    for doc in DOCUMENTS:
        content = extract_text_from_pdf(doc["path"])

        document = PropertyDocument(
            property_id=doc["property_id"],
            document_type=doc["type"],
            content=content,
            created_at=datetime.utcnow()
        )

        db.add(document)
        print(f"✅ Attached {doc['path']} to property {doc['property_id']}")

    db.commit()
    db.close()

if __name__ == "__main__":
    seed_documents()

from app.database import SessionLocal
from app.models.document import PropertyDocument
from app.models.document_chunk import DocumentChunk
from app.services.text_chunker import chunk_text

def seed_chunks():
    db = SessionLocal()

    document = db.query(PropertyDocument).first()

    if not document:
        print("❌ No document found")
        return

    chunks = chunk_text(document.content)

    for chunk in chunks:
        db.add(DocumentChunk(
            document_id=document.id,
            content=chunk
        ))

    db.commit()
    db.close()

    print(f"✅ {len(chunks)} chunks created successfully")

if __name__ == "__main__":
    seed_chunks()

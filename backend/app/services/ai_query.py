from sqlalchemy.orm import Session
from app.models.document_chunk import DocumentChunk
from app.models.document import PropertyDocument
from app.services.openai_client import ask_ai


def ask_property_ai(
    property_id: int,
    question: str,
    db: Session,
    limit: int = 10
):
    # 1. Get chunks that belong to documents of this property
    chunks = (
        db.query(DocumentChunk)
        .join(PropertyDocument)
        .filter(PropertyDocument.property_id == property_id)
        .order_by(DocumentChunk.created_at.desc())
        .limit(limit)
        .all()
    )

    if not chunks:
        return "No documents are available for this property."

    # 2. Build context for AI
    context = "\n\n".join(chunk.content for chunk in chunks)

    prompt = f"""
You are a real estate assistant.

Use ONLY the information below to answer the question.

Context:
{context}

Question:
{question}
"""

    # 3. Ask AI
    return ask_ai(prompt)

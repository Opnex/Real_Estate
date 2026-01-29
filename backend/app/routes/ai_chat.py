from typing import List, Optional
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.ai_query import ask_property_ai
from app.services.ai_search import search_properties_with_ai
from app.schemas.property import PropertyListOut

router = APIRouter(prefix="/ai", tags=["AI"])


class AIChatRequest(BaseModel):
    question: str


class AIChatResponse(BaseModel):
    answer: str
    properties: List[PropertyListOut] = []


@router.post("/chat", response_model=AIChatResponse)
def chat_with_property_ai(
    payload: AIChatRequest,
    db: Session = Depends(get_db),
):
    """
    General AI Chat that can search for properties.
    """
    result = search_properties_with_ai(payload.question, db)
    return result


@router.post("/ask-property")
def ask_ai(
    property_id: int,
    question: str,
    db: Session = Depends(get_db)
):
    """
    Ask questions about a specific property (uses RAG if documents exist).
    """
    answer = ask_property_ai(
        property_id=property_id,
        question=question,
        db=db
    )
    return {"answer": answer}

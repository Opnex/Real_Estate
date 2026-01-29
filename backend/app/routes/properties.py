from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.property import Property
from app.schemas.property import PropertyListOut, PropertyDetailOut
from typing import List

router = APIRouter(prefix="/properties", tags=["Properties"])


@router.get("/", response_model=List[PropertyListOut])
def list_properties(db: Session = Depends(get_db)):
    return db.query(Property).all()


@router.get("/{property_id}", response_model=PropertyDetailOut)
def get_property(property_id: int, db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id == property_id).first()

    if not property:
        raise HTTPException(status_code=404, detail="Property not found")

    return property

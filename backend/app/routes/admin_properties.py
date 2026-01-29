from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.property import Property
from datetime import datetime

router = APIRouter(
    prefix="/admin/properties",
    tags=["Admin - Properties"]
)


@router.post("")
def create_property(data: dict, db: Session = Depends(get_db)):
    property = Property(
        title=data["title"],
        description=data["description"],
        property_type=data["property_type"],
        transaction_type=data["transaction_type"],
        price=data["price"],
        city=data["city"],
        state=data["state"],
        cover_image=data.get("cover_image"),
        created_at=datetime.utcnow()
    )

    db.add(property)
    db.commit()
    db.refresh(property)

    return {
        "message": "Property created successfully",
        "property_id": property.id
    }


@router.get("")
def list_properties(db: Session = Depends(get_db)):
    properties = db.query(Property).order_by(Property.created_at.desc()).all()

    return [
        {
            "id": p.id,
            "title": p.title,
            "price": p.price,
            "city": p.city,
            "state": p.state,
            "transaction_type": p.transaction_type,
            "is_active": p.is_active,
            "created_at": p.created_at
        }
        for p in properties
    ]


@router.put("/{property_id}")
def update_property(
    property_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    property = db.query(Property).filter(Property.id == property_id).first()

    if not property:
        raise HTTPException(status_code=404, detail="Property not found")

    for key, value in data.items():
        if hasattr(property, key):
            setattr(property, key, value)

    db.commit()

    return {"message": "Property updated successfully"}


@router.patch("/{property_id}/toggle")
def toggle_property(property_id: int, db: Session = Depends(get_db)):
    property = db.query(Property).filter(Property.id == property_id).first()

    if not property:
        raise HTTPException(status_code=404, detail="Property not found")

    property.is_active = not property.is_active
    db.commit()

    return {
        "property_id": property.id,
        "is_active": property.is_active
    }

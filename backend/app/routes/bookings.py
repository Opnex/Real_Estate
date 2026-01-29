from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.booking import Booking
from app.models.property import Property
from app.schemas.booking import BookingCreate, BookingOut
from typing import List
from datetime import datetime

router = APIRouter(prefix="/bookings", tags=["Bookings"])


from app.services.notification import send_booking_email

@router.post("/property/{property_id}")
def request_inspection(
    property_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    # Check if property exists first
    property_obj = db.query(Property).filter(Property.id == property_id).first()
    if not property_obj:
        raise HTTPException(404, "Property not found")

    booking = Booking(
        property_id=property_id,
        full_name=data["full_name"],
        email=data["email"],
        phone=data["phone"],
        inspection_date=datetime.fromisoformat(data["inspection_date"]),
        status="pending"
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    # Send Notification (Email / Console Log)
    send_booking_email(data, property_obj.title, recipient_email="thomasopeyemi1@gmail.com")

    return {
        "message": "Inspection requested",
        "booking_id": booking.id,
        "status": booking.status
    }


@router.get("/{booking_id}")
def get_booking_status(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()

    if not booking:
        return {"error": "Booking not found"}

    return {
        "property_id": booking.property_id,
        "inspection_date": booking.inspection_date,
        "status": booking.status
    }



@router.get("/", response_model=List[BookingOut])
def list_all_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).order_by(Booking.created_at.desc()).all()

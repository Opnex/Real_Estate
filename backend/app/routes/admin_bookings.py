from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from sqlalchemy.orm import joinedload
from app.models.property import Property
from app.database import get_db
from app.models.booking import Booking
from app.dependencies.admin_auth import get_current_admin

router = APIRouter(prefix="/admin/bookings", tags=["Admin Bookings"])


@router.post("/{booking_id}/approve")
def approve_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    booking = db.query(Booking).get(booking_id)

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.status = "approved"
    db.commit()

    print(f"✅ Booking {booking_id} approved")

    return {"message": "Booking approved"}



@router.post("/{booking_id}/reschedule")
def reschedule_booking(
    booking_id: int,
    data: dict,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    booking = db.query(Booking).get(booking_id)

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.inspection_date = datetime.fromisoformat(data["inspection_date"])
    booking.status = "rescheduled"

    db.commit()

    print(f"🔄 Booking {booking_id} rescheduled")

    return {"message": "Booking rescheduled"}


@router.post("/{booking_id}/reject")
def reject_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    booking = db.query(Booking).get(booking_id)

    if not booking:
        raise HTTPException(404, "Booking not found")

    booking.status = "rejected"
    db.commit()

    print(f"❌ Booking {booking_id} rejected")

    return {"message": "Booking rejected"}


@router.get("/")
def list_bookings(
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return (
        db.query(Booking)
        .order_by(Booking.created_at.desc())
        .all()
    )



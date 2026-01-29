from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date
from app.database import get_db
from app.models.property import Property
from app.models.booking import Booking
from app.dependencies.admin_auth import get_current_admin

router = APIRouter(
    prefix="/admin/dashboard",
    tags=["Admin Dashboard"]
)

@router.get("/stats")
def dashboard_stats(
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return {
        "total_properties": db.query(Property).count(),
        "total_bookings": db.query(Booking).count(),
        "pending_bookings": db.query(Booking).filter(Booking.status == "pending").count(),
        "approved_bookings": db.query(Booking).filter(Booking.status == "approved").count(),
        "rejected_bookings": db.query(Booking).filter(Booking.status == "rejected").count(),
        "today_bookings": db.query(Booking)
            .filter(func.date(Booking.created_at) == date.today())
            .count()
    }

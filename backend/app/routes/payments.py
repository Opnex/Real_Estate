import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.payment import Payment
from app.models.booking import Booking

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/booking/{booking_id}")
def initiate_payment(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).get(booking_id)

    if not booking:
        raise HTTPException(404, "Booking not found")

    payment = Payment(
        booking_id=booking_id,
        amount=5000.00,  # inspection fee (configurable later)
        reference=str(uuid.uuid4()),
        status="pending"
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return {
        "payment_reference": payment.reference,
        "amount": payment.amount,
        "payment_url": f"https://paystack.mock/pay/{payment.reference}"
    }

@router.post("/verify/{reference}")
def verify_payment(
    reference: str,
    db: Session = Depends(get_db)
):
    payment = db.query(Payment).filter(Payment.reference == reference).first()

    if not payment:
        raise HTTPException(404, "Payment not found")

    payment.status = "success"
    payment.booking.status = "approved"

    db.commit()

    return {
        "message": "Payment verified",
        "booking_status": payment.booking.status
    }

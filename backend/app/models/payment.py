from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id", ondelete="CASCADE"))
    amount = Column(Float, nullable=False)
    reference = Column(String(100), unique=True)
    status = Column(String(50), default="pending")  # pending | success | failed
    created_at = Column(DateTime, default=datetime.utcnow)

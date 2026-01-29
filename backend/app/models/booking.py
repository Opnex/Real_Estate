from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Boolean

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id", ondelete="CASCADE"))
    property = relationship("Property", backref="bookings")

    full_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)

    inspection_date = Column(DateTime, nullable=False)
    status = Column(String(20), default="pending")
    is_active = Column(Boolean, default=True)


    created_at = Column(DateTime, default=datetime.utcnow)

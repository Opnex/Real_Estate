from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(255), nullable=False)
    description = Column(String(1000), nullable=True)

    property_type = Column(String(50), nullable=False)       # house | land | commercial
    transaction_type = Column(String(50), nullable=False)    # sale | lease

    price = Column(Float, nullable=False)

    city = Column(String(100), nullable=False)
    state = Column(String(100), nullable=False)

    cover_image = Column(String(255), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

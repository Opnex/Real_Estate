from pydantic import BaseModel
from datetime import datetime


class BookingCreate(BaseModel):
    full_name: str
    email: str
    phone: str
    inspection_date: datetime


class BookingOut(BookingCreate):
    id: int
    property_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

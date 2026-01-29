from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PropertyListOut(BaseModel):
    id: int
    title: str
    property_type: str
    transaction_type: str
    price: int
    city: str
    state: str
    cover_image: Optional[str]

    class Config:
        from_attributes = True


class PropertyDetailOut(PropertyListOut):
    description: str
    created_at: datetime

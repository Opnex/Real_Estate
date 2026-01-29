from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class PropertyImage(Base):
    __tablename__ = "property_images"

    id = Column(Integer, primary_key=True)
    property_id = Column(Integer, ForeignKey("properties.id", ondelete="CASCADE"))
    image_path = Column(String(255))

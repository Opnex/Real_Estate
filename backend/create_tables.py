from app.database import engine
from app.database import Base

# import all models so SQLAlchemy sees them
from app.models.property import Property
from app.models.document import PropertyDocument
from app.models.document_chunk import DocumentChunk

print("Creating missing tables...")
Base.metadata.create_all(bind=engine)
print("✅ Tables created successfully")

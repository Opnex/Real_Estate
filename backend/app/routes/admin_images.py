import os
from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.property_image import PropertyImage
from app.dependencies.admin_auth import get_current_admin

UPLOAD_DIR = "uploads/properties"

router = APIRouter(
    prefix="/admin/images",
    tags=["Admin Images"]
)


@router.post("/property/{property_id}")
def upload_image(
    property_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = f"{UPLOAD_DIR}/{property_id}_{file.filename}"

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    image = PropertyImage(
        property_id=property_id,
        image_path=file_path
    )

    db.add(image)
    db.commit()

    return {"message": "Image uploaded"}

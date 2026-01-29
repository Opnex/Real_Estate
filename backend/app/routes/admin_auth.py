from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.admin import Admin
from app.utils.security import hash_password, verify_password
from app.utils.jwt import create_access_token

router = APIRouter(prefix="/admin/auth", tags=["Admin Auth"])

@router.post("/register")
def register_admin(data: dict, db: Session = Depends(get_db)):
    admin = Admin(
        email=data["email"],
        password=hash_password(data["password"])
    )
    db.add(admin)
    db.commit()
    return {"message": "Admin created"}

@router.post("/login")
def login_admin(data: dict, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.email == data["email"]).first()

    if not admin or not verify_password(data["password"], admin.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": admin.email})

    return {"access_token": token}

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from app.database import engine, Base
from app.routes import (
    ai_chat,
    properties,
    bookings,
    admin_bookings,
    admin_properties,
    admin_auth,
    admin_documents,
    admin_images,
    admin_dashboard,
    payments
)

load_dotenv()  # must be first

app = FastAPI(title="AI Real Estate API")

# --- CORS Configuration ---
origins = [
    "http://localhost:5173",  # Vite default
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000",
    "http://localhost:5174",
    "http://localhost:5175",
    "http://127.0.0.1:5174",
    "http://127.0.0.1:5175",
]

import os

# ... imports ...

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

Base.metadata.create_all(bind=engine)

# --- Routers ---
app.include_router(ai_chat.router)
app.include_router(properties.router)
app.include_router(bookings.router)
app.include_router(admin_bookings.router)
app.include_router(admin_properties.router)
app.include_router(admin_auth.router)
app.include_router(admin_documents.router)
app.include_router(admin_images.router)
app.include_router(admin_dashboard.router)
app.include_router(payments.router)

@app.get("/")
def root():
    return {"status": "API is running"}

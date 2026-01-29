from datetime import datetime
from app.database import SessionLocal
from app.models.property import Property

def seed_properties():
    db = SessionLocal()

    properties = [
        Property(
            title="4-Bedroom Bungalow at GRA Extension, Ijebu Ode",
            description="A well-finished 4-bedroom bungalow with modern amenities suitable for a family.",
            property_type="house",
            transaction_type="sale",
            price=180000000,
            city="Ijebu Ode",
            state="Ogun",
            cover_image="https://images.unsplash.com/photo-1568605114967-8130f3a36994?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            created_at=datetime.utcnow()
        ),
        Property(
            title="Land for Sale in Ikorodu",
            description="Dry land suitable for residential development in a fast-growing area.",
            property_type="land",
            transaction_type="sale",
            price=25000000,
            city="Ikorodu",
            state="Lagos",
            cover_image="https://images.unsplash.com/photo-1500382017468-9049fed747ef?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            created_at=datetime.utcnow()
        ),
        Property(
            title="Modern Office Complex in Ibadan",
            description="Strategic commercial property located in the heart of Ibadan business district.",
            property_type="commercial",
            transaction_type="sale",
            price=40000000,
            city="Ibadan",
            state="Oyo",
            cover_image="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            created_at=datetime.utcnow()
        ),
        Property(
            title="Farmland in Ogun State",
            description="Expansive farmland available for lease. Perfect for crop farming or animal husbandry.",
            property_type="land",
            transaction_type="lease",
            price=15000000,
            city="Abeokuta",
            state="Ogun",
            cover_image="https://images.unsplash.com/photo-1500937386664-56d1dfef3854?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            created_at=datetime.utcnow()
        ),
        Property(
            title="Luxury Duplex in Lekki Phase 1",
            description="5-Bedroom fully detached duplex with swimming pool and cinema.",
            property_type="house",
            transaction_type="sale",
            price=450000000,
            city="Lekki",
            state="Lagos",
            cover_image="https://images.unsplash.com/photo-1600596542815-e32cbb7e324c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            created_at=datetime.utcnow()
        ),
    ]

    db.add_all(properties)
    db.commit()

    for p in properties:
        print(f"✅ Created property {p.id}: {p.title}")

    db.close()

if __name__ == "__main__":
    seed_properties()

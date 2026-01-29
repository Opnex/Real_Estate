from app.database import SessionLocal, engine
from app.models.property import Property
from sqlalchemy import text

def reset_db():
    db = SessionLocal()
    try:
        # Delete all existing properties to clear duplicates and old bad data
        db.query(Property).delete()
        db.commit()
        print("🗑️  Deleted all existing properties.")
    except Exception as e:
        print(f"❌ Error deleting properties: {e}")
        db.rollback()
    finally:
        db.close()

def seed_db():
    db = SessionLocal()
    try:
        properties = [
            Property(
                title="4-Bedroom Bungalow at GRA Extension",
                description="A well-finished 4-bedroom bungalow with modern amenities suitable for a family.",
                property_type="house",
                transaction_type="sale",
                price=180000000,
                city="Ijebu Ode",
                state="Ogun",
                cover_image="https://images.unsplash.com/photo-1568605114967-8130f3a36994?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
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
            ),
            Property(
                title="Modern Office Complex",
                description="Strategic commercial property located in the heart of Ibadan business district.",
                property_type="commercial",
                transaction_type="sale",
                price=40000000,
                city="Ibadan",
                state="Oyo",
                cover_image="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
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
            ),
            Property(
                title="Luxury Duplex in Lekki",
                description="5-Bedroom fully detached duplex with swimming pool and cinema.",
                property_type="house",
                transaction_type="sale",
                price=450000000,
                city="Lekki",
                state="Lagos",
                cover_image="https://images.unsplash.com/photo-1600596542815-e32cbb7e324c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
            ),
        ]
        
        db.add_all(properties)
        db.commit()
        print(f"✅ Successfully created {len(properties)} new properties with Unsplash images.")
    except Exception as e:
        print(f"❌ Error seeding properties: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_db()
    seed_db()

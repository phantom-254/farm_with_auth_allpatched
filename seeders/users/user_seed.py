from app.models.users.user_model import User
from app.db.session import SessionLocal

def seed_users():
    db = SessionLocal()
    if not db.query(User).filter(User.email == "admin@example.com").first():
        user = User(
            username="admin",
            email="admin@example.com",
            password="admin123",
            name="Admin",
            role="admin",
            is_active=True,
        )
        db.add(user)
        db.commit()
        print("Record created successfully.")
        db.close()
    else:
        print("Record already exists")


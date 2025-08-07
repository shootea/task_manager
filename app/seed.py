from .database import Base, engine, SessionLocal
from .models import User
from .utils import hash_password

Base.metadata.create_all(bind=engine)
db = SessionLocal()

users = [
    {"username": "admin_user", "email": "admin@example.com", "password": "admin123"},
    {"username": "john_doe", "email": "john@example.com", "password": "john123"},
    {"username": "jane_smith", "email": "jane@example.com", "password": "jane123"}
]

for u in users:
    if not db.query(User).filter_by(username=u["username"]).first():
        db.add(User(username=u["username"], email=u["email"], password=hash_password(u["password"])))

db.commit()
db.close()

print("✅ Seed data inserted successfully.") 
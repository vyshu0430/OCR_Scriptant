from src.database import SessionLocal
import src.models as models

db = SessionLocal()
users = db.query(models.User).all()
print("DATABASE USERS:")
for u in users:
    print(f"ID: {u.id}, Email: {u.email}, Name: '{u.full_name}'")
db.close()

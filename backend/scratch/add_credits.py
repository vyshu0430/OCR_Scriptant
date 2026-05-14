from sqlalchemy.orm import Session
from src.database import SessionLocal
import src.models as models

def add_credits(email: str, amount: int):
    db = SessionLocal()
    user = db.query(models.User).filter(models.User.email == email).first()
    if user:
        user.credits += amount
        db.commit()
        print(f"Added {amount} credits to {email}. Total: {user.credits}")
    else:
        print(f"User {email} not found")
    db.close()

if __name__ == "__main__":
    add_credits("221fa04721@gmail.com", 100)

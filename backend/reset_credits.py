from src.database import SessionLocal
from src.models import User

def reset_credits():
    db = SessionLocal()
    try:
        users = db.query(User).all()
        for user in users:
            user.credits = 100
            user.plan_type = "Pro"
        db.commit()
        print("Success: Reset credits for all users.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    reset_credits()

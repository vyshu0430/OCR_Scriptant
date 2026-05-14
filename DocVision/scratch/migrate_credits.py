from src.database import engine
from sqlalchemy import text

def migrate():
    print("Starting Database Migration...")
    try:
        with engine.connect() as conn:
            # Add credits column to users table
            conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS credits INTEGER DEFAULT 3"))
            # Ensure all existing users have at least 3 credits (not NULL)
            conn.execute(text("UPDATE users SET credits = 3 WHERE credits IS NULL"))
            conn.commit()
            print("Successfully added 'credits' column to 'users' table.")
    except Exception as e:
        print(f"Migration Error: {e}")

if __name__ == "__main__":
    migrate()

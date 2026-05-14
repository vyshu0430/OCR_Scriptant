import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import engine
from sqlalchemy import text

if __name__ == "__main__":
    with engine.connect() as conn:
        try:
            conn.execute(text("ALTER TABLE users ADD COLUMN plan_type VARCHAR DEFAULT 'Free'"))
            conn.commit()
            print("Successfully added plan_type to users.")
        except Exception as e:
            print(f"Error adding plan_type: {e}")
        
        try:
            conn.execute(text("ALTER TABLE users ADD COLUMN credits INTEGER DEFAULT 15"))
            conn.commit()
            print("Successfully added credits to users.")
        except Exception as e:
            print(f"Error adding credits: {e}")

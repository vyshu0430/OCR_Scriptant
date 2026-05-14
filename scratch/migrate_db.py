
from sqlalchemy import text
from src.database import engine

with engine.connect() as conn:
    try:
        conn.execute(text("ALTER TABLE extractions ADD COLUMN data JSON;"))
        conn.commit()
        print("Successfully added 'data' column to 'extractions' table.")
    except Exception as e:
        print(f"Error adding column: {e}")

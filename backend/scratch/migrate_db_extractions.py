import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import engine
from sqlalchemy import text

if __name__ == "__main__":
    with engine.connect() as conn:
        commands = [
            "ALTER TABLE extractions ADD COLUMN file_type VARCHAR",
            "ALTER TABLE extractions ADD COLUMN file_size VARCHAR",
            "ALTER TABLE extractions ADD COLUMN is_favorite BOOLEAN DEFAULT FALSE",
            "ALTER TABLE extractions ADD COLUMN collection_id INTEGER REFERENCES collections(id)"
        ]
        for cmd in commands:
            try:
                conn.execute(text(cmd))
                conn.commit()
                print(f"Success: {cmd}")
            except Exception as e:
                conn.rollback()
                print(f"Skipped (likely exists): {cmd}")

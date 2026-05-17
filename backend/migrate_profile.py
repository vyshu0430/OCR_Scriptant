import sqlite3
import os
from sqlalchemy import create_engine, text

# Try to connect to the DB and add columns
DATABASE_URL = "postgresql://postgres:postgres123@localhost/Scriptant"

try:
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        columns = [
            "username VARCHAR",
            "bio VARCHAR",
            "location VARCHAR",
            "website VARCHAR",
            "phone_number VARCHAR",
            "gender VARCHAR",
            "dob VARCHAR",
            "avatar_url VARCHAR"
        ]
        for col in columns:
            try:
                conn.execute(text(f"ALTER TABLE users ADD COLUMN {col}"))
                print(f"Added {col}")
            except Exception as e:
                print(f"Column {col.split()[0]} might already exist or error: {e}")
        conn.commit()
    print("Migration finished.")
except Exception as e:
    print(f"Migration failed: {e}")

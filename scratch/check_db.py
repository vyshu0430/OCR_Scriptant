
from sqlalchemy import create_engine
from src.database import SessionLocal
from src.models import ExtractionHistory

db = SessionLocal()
results = db.query(ExtractionHistory).all()
for r in results:
    print(f"ID: {r.id}, Name: {r.filename}, Has Data: {r.data is not None}")
    if r.data:
        print(f"  Data Keys: {r.data.keys() if hasattr(r.data, 'keys') else 'Not a dict'}")
db.close()

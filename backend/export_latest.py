from src.database import SessionLocal
from src.models import ExtractionHistory
import json

def export_latest():
    db = SessionLocal()
    try:
        ext = db.query(ExtractionHistory).filter(ExtractionHistory.filename.like("%c02.pdf%")).order_by(ExtractionHistory.id.desc()).first()
        if ext:
            with open("latest_ext_data.json", "w") as f:
                json.dump(ext.data, f, indent=2)
            print(f"Exported {ext.filename} (ID: {ext.id}) to latest_ext_data.json")
    finally:
        db.close()

if __name__ == "__main__":
    export_latest()

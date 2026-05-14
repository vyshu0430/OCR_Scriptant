from src.database import SessionLocal
from src.models import ExtractionHistory
import json

def inspect_history():
    db = SessionLocal()
    try:
        # Get all extractions with pdf in name
        extractions = db.query(ExtractionHistory).filter(ExtractionHistory.filename.like("%pdf%")).order_by(ExtractionHistory.id.desc()).limit(10).all()
        
        for ext in extractions:
            print(f"\n--- {ext.filename} (ID: {ext.id}) ---")
            if ext.data and "data" in ext.data:
                # Some have 'data' as list, some as dict?
                d = ext.data["data"]
                if isinstance(d, list):
                    for p in d:
                        blocks = p.get("blocks", [])
                        print(f"  Page {p.get('page')}: {len(blocks)} blocks")
                        for b in blocks[:5]: # Print first 5 blocks
                            print(f"    [{b.get('type')}]: {b.get('text', '')[:50]}")
                elif isinstance(d, dict) and "pages" in d:
                    for p in d["pages"]:
                        blocks = p.get("blocks", [])
                        print(f"  Page {p.get('page_number', '?')}: {len(blocks)} blocks")
                        for b in blocks[:5]:
                            print(f"    [{b.get('type')}]: {b.get('text', '')[:50]}")
            else:
                print("  No 'data' found in ext.data")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    inspect_history()

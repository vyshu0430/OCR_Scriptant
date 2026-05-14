import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import engine, Base
from src import models

if __name__ == "__main__":
    print("Creating missing tables...")
    Base.metadata.create_all(bind=engine)
    print("Done!")

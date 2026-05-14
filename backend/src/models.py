from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from src.database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    credits = Column(Integer, default=15) # Boosted bonus: 15 credits for new users
    plan_type = Column(String, default="Free") # Free, Pro, Business
    
    extractions = relationship("ExtractionHistory", back_populates="owner")
    collections = relationship("Collection", back_populates="owner")

class ExtractionHistory(Base):
    __tablename__ = "extractions"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    file_type = Column(String, nullable=True)
    file_size = Column(String, nullable=True)
    is_favorite = Column(Boolean, default=False)
    date = Column(String)
    time = Column(String)
    data = Column(JSON, nullable=True) # Full extraction result
    user_id = Column(Integer, ForeignKey("users.id"))
    collection_id = Column(Integer, ForeignKey("collections.id"), nullable=True)

    owner = relationship("User", back_populates="extractions")
    collection = relationship("Collection", back_populates="extractions")

class Collection(Base):
    __tablename__ = "collections"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="collections")
    extractions = relationship("ExtractionHistory", back_populates="collection")

class GuestUsage(Base):
    __tablename__ = "guest_usage"
    id = Column(Integer, primary_key=True, index=True)
    ip_address = Column(String, unique=True, index=True)
    count = Column(Integer, default=0)
    last_usage = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

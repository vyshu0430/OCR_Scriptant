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
    credits = Column(Integer, default=2) # Default for new users on Free tier
    plan_type = Column(String, default="Free") # Free, Basic, Premium, Pro
    
    # New Profile Fields
    username = Column(String, nullable=True)
    bio = Column(String, nullable=True)
    location = Column(String, nullable=True)
    website = Column(String, nullable=True)
    phone_number = Column(String, nullable=True)
    gender = Column(String, nullable=True)
    dob = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)

    extractions = relationship("ExtractionHistory", back_populates="owner")
    collections = relationship("Collection", back_populates="owner")
    notifications = relationship("Notification", back_populates="owner")

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    message = Column(String)
    type = Column(String, default="info") # info, success, warning, system
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="notifications")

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

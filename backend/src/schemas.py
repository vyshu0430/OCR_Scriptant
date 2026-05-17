from pydantic import BaseModel, EmailStr
from typing import Optional, Any
from datetime import datetime

class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserUpdate(BaseModel):
    full_name: str

class Token(BaseModel):
    access_token: str
    token_type: str

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    is_active: bool
    credits: int
    plan_type: str
    created_at: datetime
    # New Profile Fields
    username: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    website: Optional[str] = None
    phone_number: Optional[str] = None
    gender: Optional[str] = None
    dob: Optional[str] = None
    avatar_url: Optional[str] = None

    class Config:
        from_attributes = True

class CollectionBase(BaseModel):
    name: str

class CollectionCreate(CollectionBase):
    pass

class CollectionResponse(CollectionBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ExtractionHistoryBase(BaseModel):
    filename: str
    date: str
    time: str
    file_type: Optional[str] = None
    file_size: Optional[str] = None
    is_favorite: Optional[bool] = False
    collection_id: Optional[int] = None
    data: Optional[Any] = None # Added support for large extraction JSON

class ExtractionHistoryCreate(ExtractionHistoryBase):
    pass

class ExtractionHistoryUpdate(BaseModel):
    filename: Optional[str] = None
    is_favorite: Optional[bool] = None
    collection_id: Optional[int] = None

class ExtractionHistoryResponse(ExtractionHistoryBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

class NotificationResponse(BaseModel):
    id: int
    title: str
    message: str
    type: str
    is_read: bool
    created_at: datetime
    user_id: int

    class Config:
        from_attributes = True

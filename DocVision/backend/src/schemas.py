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
    created_at: datetime

    class Config:
        from_attributes = True

class ExtractionHistoryBase(BaseModel):
    filename: str
    date: str
    time: str
    data: Optional[Any] = None # Added support for large extraction JSON

class ExtractionHistoryCreate(ExtractionHistoryBase):
    pass

class ExtractionHistoryResponse(ExtractionHistoryBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

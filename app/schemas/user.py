from pydantic import BaseModel
from app.models.enums import UserRole
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    fullname: str
    username: str
    password: str
    foto : Optional[str] = None
    gmail: Optional[str] = None
    Birthday: Optional[datetime] = None
    role: UserRole

class UserRead(BaseModel):
    id: int
    fullname: str
    username: str
    role: UserRole
    created_at: datetime
    gmail: Optional[str] = None
    Birthday: Optional[datetime] = None
    qr_token: Optional[str] = None
    foto : Optional[str] = None

    class Config:
        orm_mode = True

class UserUpdate(BaseModel):
    fullname: Optional[str] = None
    username: Optional[str] = None
    foto : Optional[str] = None
    gmail: Optional[str] = None
    Birthday: Optional[datetime] = None
    password: Optional[str] = None
    role: Optional[UserRole] = None


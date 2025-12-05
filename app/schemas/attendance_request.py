from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AttendanceRequestCreate(BaseModel):
    user_id: int
    room_id: int
    request_date: datetime
    request_type: str  # e.g., "check_in", "check_out"
    file_proof: Optional[str] = None  # URL or path to the proof file
    reason: Optional[str] = None

class AttendanceRequestUpdate(BaseModel):
    request_type: Optional[str] = None
    file_proof: Optional[str] = None
    reason: Optional[str] = None
    status: Optional[str] = None  # e.g., "pending", "approved", "rejected"

class AttendanceRequestRead(BaseModel):
    id: int
    user_id: int
    room_id: int
    request_date: datetime
    request_type: str
    file_proof: Optional[str] = None
    reason: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

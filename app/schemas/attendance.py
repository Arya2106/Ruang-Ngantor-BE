from pydantic import BaseModel
from app.schemas.user import UserRead
from datetime import datetime
from app.schemas.room import RoomRead
from typing import Optional

class AttendanceRead(BaseModel):
    id: Optional[int]
    user: UserRead
    room: RoomRead
    check_in : Optional[datetime] = None
    check_out : Optional[datetime] = None
    status : str
    note : Optional[str] =None

class AttendanceCreate(BaseModel):
    user_id:int
    room_id: int
    check_in : Optional[datetime] = None
    check_out : Optional[datetime] = None
    status : str
    note : Optional[str] =None

class AttendanceUpdate(BaseModel):
    room_id : Optional[int] = None
    check_in : Optional[datetime] = None
    check_out : Optional[datetime] = None
    status : Optional[str] = None
    note : Optional[str] =None
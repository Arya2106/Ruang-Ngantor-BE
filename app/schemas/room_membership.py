from pydantic import BaseModel
from app.schemas.user import UserRead
from app.models.enums import MembershipRole
from app.schemas.room import RoomRead
from typing import Optional

class RoomMembershipCreate(BaseModel):
    user_id: int
    room_id: int
    role_in_room: MembershipRole

class RoomMembershipRead(BaseModel):
    id: int
    room:RoomRead
    user:UserRead
    role_in_room: str

    class Config:
        orm_mode = True

class RoomMembershipUpdate(BaseModel):
    user_id: Optional[int] = None
    room_id: Optional[int] = None
    role_in_room: Optional[MembershipRole] = None





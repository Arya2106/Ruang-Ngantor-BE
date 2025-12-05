from pydantic import BaseModel
from datetime import datetime


class UserBase(BaseModel):
    id: int
    fullname:str

    class Config:
        orm_mode = True

class PersonalMessageCreate(BaseModel):
    receiver_id: int
    message: str

class PersonalMessageResponse(BaseModel):
    id: int
    sender: UserBase
    receiver: UserBase
    message: str
    created_at: datetime 
    is_read: bool

    class Config:
        orm_mode = True

class RoomMessageCreate(BaseModel):
    room_id: int
    message: str

class RoomMessageResponse(BaseModel):
    id: int
    user: UserBase
    room_id: int
    message: str
    created_at: datetime 

    class Config:
        orm_mode = True

class TeamMessageCreate(BaseModel):
    task_id: int
    message: str

class TeamMessageResponse(BaseModel):
    id: int
    user: UserBase
    task_id: int
    message: str
    created_at: datetime 

    class Config:
        orm_mode = True
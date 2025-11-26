from pydantic import BaseModel
from app.schemas.room import RoomRead
from typing import Optional

class TaskRead(BaseModel):
    id:int
    title:str
    status: str
    description:str

class TaskCreate(BaseModel):
    title:str
    status :str
    description:str

class TaskUpdate(BaseModel):
    title:Optional[str] = None
    room_id : Optional[str] = None
    status :Optional[str] = None
    description:Optional[str] =None


    
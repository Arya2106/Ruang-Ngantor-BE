from pydantic import BaseModel
from typing import Optional

class RoomRead(BaseModel):
    id: int
    name: str

class RoomCreate(BaseModel):
    name: str

class RoomUpdate(BaseModel):
    name: Optional[str] = None
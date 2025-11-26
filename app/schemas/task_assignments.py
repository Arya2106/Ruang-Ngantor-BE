from pydantic import BaseModel
from typing import Optional
from app.schemas.user import UserRead
from app.schemas.room import RoomRead
from app.schemas.tasks import TaskRead


class TaskAssignmentsRead(BaseModel):
    id : int
    user : UserRead
    task : TaskRead
    room : RoomRead

class TaskAssignmentCreate(BaseModel):
    user_id : int
    task_id : int
    room_id : int

class TaskAssignmentUpdate(BaseModel):
    user_id:Optional[int] = None
    room_id:Optional[int] = None
    task_id:Optional[int] = None
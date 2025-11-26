from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session
from app.schemas.room import RoomRead,RoomCreate,RoomUpdate
from app.crud import room as crud_room
from app.database import get_db

router = APIRouter()

@router.get("/rooms", response_model=list[RoomRead])
def read_rooms(db: Session = Depends(get_db)):
    rooms = crud_room.get_rooms(db)
    return rooms

@router.post("/room",response_model=RoomRead,status_code=status.HTTP_201_CREATED)
def create_room(room_create: RoomCreate,db: Session = Depends(get_db)):
    db_room = crud_room.create_room(db,room_create)
    return db_room

@router.put("/room/{room_id}",response_model=RoomUpdate,status_code=status.HTTP_200_OK)
def update_room(room_id:int,room_update:RoomUpdate,db:Session=Depends(get_db)):
    room = crud_room.update_room(db,room_update,room_id)
    return room

@router.delete("/room/{room_id}",status_code=status.HTTP_200_OK)
def delete_room(room_id:int,db:Session=Depends(get_db)):
    room = crud_room.delete_room(db,room_id)
    return room
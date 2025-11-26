from sqlalchemy.orm import Session
from app.models import rooms 
from app.schemas.room import RoomCreate,RoomRead,RoomUpdate


def get_rooms(db: Session):
    return db.query(rooms.Room).all()

def create_room(db: Session, room_create: RoomCreate):
    db_room = rooms.Room(name=room_create.name)
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room  

def update_room(db:Session,room_update:RoomUpdate,room_id:int):
    db_room = db.query(rooms.Room).filter(rooms.Room.id == room_id).first()
    if not db_room:
        return None
    if room_update.name :
        db_room.name = room_update.name
    db.commit()
    db.refresh(db_room)
    return db_room

def delete_room(db:Session,room_id:int):
    db_room = db.query(rooms.Room).filter(rooms.Room.id == room_id).first()
    if not db_room:
        return None
    db.delete(db_room)
    db.commit()
    return db_room

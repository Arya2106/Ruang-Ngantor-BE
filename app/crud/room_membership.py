from sqlalchemy.orm import Session
from app.models import room_membership 
from app.schemas.room_membership import RoomMembershipCreate,RoomMembershipUpdate


def get_my_room_membership(db: Session,user_id:int):
    return db.query(room_membership.Room_Membership).filter(room_membership.Room_Membership.user_id == user_id).all()
    
def get_room_membership(db: Session):
    return db.query(room_membership.Room_Membership).all()

def create_room_membership(db:Session,room_membership_create:RoomMembershipCreate):
    db_room_membership = room_membership.Room_Membership(
        user_id=room_membership_create.user_id,
        room_id=room_membership_create.room_id,
        role_in_room=room_membership_create.role_in_room
    )
    db.add(db_room_membership)
    db.commit()
    db.refresh(db_room_membership)
    return db_room_membership

def update_room_membership(db:Session,room_membership_update:RoomMembershipUpdate,room_membership_id:int):
    db_room_membership = db.query(room_membership.Room_Membership).filter(room_membership.Room_Membership.id == room_membership_id).first()
    if not db_room_membership:
        return None
    if room_membership_update.user_id :
        db_room_membership.user_id = room_membership_update.user_id
    if room_membership_update.room_id :
        db_room_membership.room_id = room_membership_update.room_id
    if room_membership_update.role_in_room :
        db_room_membership.role_in_room = room_membership_update.role_in_room
    db.commit()
    db.refresh(db_room_membership)
    return db_room_membership

def delete_room_membership(db:Session,room_membership_id:int):
    db_room_membership = db.query(room_membership.Room_Membership).filter(room_membership.Room_Membership.id == room_membership_id).first()
    if not db_room_membership:
        return None
    db.delete(db_room_membership)
    db.commit()
    return db_room_membership
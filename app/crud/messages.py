from sqlalchemy.orm import Session
from app import models
from app.schemas.messages import (
    PersonalMessageCreate, 
    RoomMessageCreate, 
    TeamMessageCreate
)

def mark_as_read(db: Session, sender: int, receiver: int):
    """
    Mark semua pesan dari 'sender' ke 'receiver' sebagai read
    """
    db.query(models.messages.PersonalMessage).filter(
        models.messages.PersonalMessage.sender_id == sender,
        models.messages.PersonalMessage.receiver_id == receiver,
        models.messages.PersonalMessage.is_read == False
    ).update({"is_read": True})
    
    db.commit()
    return True

def send_personal_message(db: Session, sender_id:int,data:PersonalMessageCreate):
    msg = models.messages.PersonalMessage(
        sender_id=sender_id,
        receiver_id=data.receiver_id,
        message=data.message,
        is_read=False
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg

def get_personal_chat(db:Session,user1:int,user2:int):
    return db.query(models.messages.PersonalMessage).filter(
        ((models.messages.PersonalMessage.sender_id == user1) &
        (models.messages.PersonalMessage.receiver_id == user2)) |
        ((models.messages.PersonalMessage.sender_id == user2) &
        (models.messages.PersonalMessage.receiver_id == user1))
        ).order_by(models.messages.PersonalMessage.created_at.asc()).all()

def send_personal_message(
        db: Session,
        sender_id: int,
        data: PersonalMessageCreate,
        is_read: bool = False      # ✅ TAMBAH PARAM
):
    msg = models.messages.PersonalMessage(
        sender_id=sender_id,
        receiver_id=data.receiver_id,
        message=data.message,
        is_read=is_read           # ✅ PAKE PARAM
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg

def get_room_messages(db:Session,room_id:int):
    return db.query(models.messages.RoomMessages).filter(models.messages.RoomMessages.room_id == room_id).order_by(models.messages.RoomMessages.created_at.asc()).all()

def send_team_message(db:Session,user_id:int,data:TeamMessageCreate):
    msg = models.messages.TeamMessage(
        user_id=user_id,
        task_id=data.task_id,
        message=data.message
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg

def get_team_messages(db:Session,task_id:int):
    return db.query(models.messages.TeamMessages).filter(models.messages.TeamMessages.task_id == task_id).order_by(models.messages.TeamMessages.created_at.asc()).all()
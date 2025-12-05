from fastapi import APIRouter,status,HTTPException,Depends
from sqlalchemy.orm import Session
from app.schemas.room_membership import RoomMembershipRead,RoomMembershipCreate,RoomMembershipUpdate
from app.crud import room_membership as crud_room_membership
from app.database import get_db
from app.core.deps import get_current_user
from typing import List

router = APIRouter()

@router.get("/my_room_membership", response_model=List[RoomMembershipRead])
def read_my_room_membership(db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    room_membership = crud_room_membership.get_my_room_membership(db, user.id)
    return room_membership

@router.get("/room_membership",response_model=list[RoomMembershipRead],status_code=status.HTTP_200_OK)
def read_room_membership(db:Session = Depends(get_db)):
    room_membership = crud_room_membership.get_room_membership(db)
    return room_membership

@router.post("/room_membership",response_model=RoomMembershipRead,status_code=status.HTTP_201_CREATED)
def create_room_membership(room_membership_create:RoomMembershipCreate,db:Session=Depends(get_db)):
    room_membership = crud_room_membership.create_room_membership(db,room_membership_create)
    return room_membership

@router.put("/room_membership/{room_membership_id}",response_model=RoomMembershipRead,status_code=status.HTTP_200_OK)
def update_room_membership(room_membership_id:int,room_membership_update:RoomMembershipUpdate,db:Session=Depends(get_db)):
    room_membership = crud_room_membership.update_room_membership(db,room_membership_update,room_membership_id)
    return room_membership

@router.delete("/room_membership/{room_membership_id}", status_code=status.HTTP_200_OK)
def delete_room_membership(room_membership_id:int,db:Session = Depends(get_db)):
    room_membership = crud_room_membership.delete_room_membership(db,room_membership_id)
    return room_membership
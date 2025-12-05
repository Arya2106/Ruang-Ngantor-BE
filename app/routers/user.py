from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import UserRead, UserCreate, UserUpdate
from app.models import user as models_user
from app.core.deps import get_current_user
from app.crud import user as crud_user  # pakai alias supaya tidak bentrok
from app.database import get_db
from app.core.deps import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/profile", response_model=UserRead)
def read_profile(current_user = Depends(get_current_user)):
    return current_user

@router.get("/{user_id}", response_model=UserRead)
def read_user(user_id:int,db: Session = Depends(get_db)):
    user = crud_user.get_user(db,user_id)
    return user



@router.get("/", response_model=list[UserRead])
def read_users(db: Session = Depends(get_db)):
    users = crud_user.get_users(db)
    return users    

@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = crud_user.create_user(db, user)
    return db_user

@router.put("/{user_id}", response_model=UserRead,status_code=status.HTTP_200_OK)
def update_user(user_id:int,user_update:UserUpdate,db: Session = Depends(get_db)):
    users = crud_user.update_user(db,user_update,user_id)
    return users

@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id:int,db: Session = Depends(get_db)):
    users = crud_user.delete_user(db,user_id)
    return users
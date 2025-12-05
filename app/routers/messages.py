from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session
from app.crud import messages as crud_message
from app.database import get_db
from app.schemas.messages import PersonalMessageCreate,PersonalMessageResponse,RoomMessageCreate,RoomMessageResponse,TeamMessageCreate,TeamMessageResponse
from app.core.deps import get_current_user
router = APIRouter(
    prefix="/messages",
    tags=["Messages"],
)

@router.post("personal/send",response_model=PersonalMessageResponse,status_code=status.HTTP_201_CREATED)
def send_personal_message(data:PersonalMessageCreate,db:Session = Depends(get_db),user:dict = Depends(get_current_user)):
    msg = crud_message.send_personal_message(db,curent_user.id,data)
    return msg

@router.get(
    "/personal/{user_id}",
    response_model=list[PersonalMessageResponse],
    status_code=status.HTTP_200_OK
)
def get_personal_chat(
    user_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):

    # ✅ tandai semua pesan dari lawan ke user login jadi read
    crud_message.mark_as_read(
        db,
        sender=user_id,         # lawan chat
        receiver=current_user.id
    )

    # ✅ ambil semua chat
    chats = crud_message.get_personal_chat(
        db,
        current_user.id,
        user_id
    )

    return chats


@router.post("/room/send",response_model=RoomMessageResponse,status_code=status.HTTP_201_CREATED)
def send_room_message(data:RoomMessageCreate,db:Session = Depends(get_db),user:dict = Depends(get_current_user)):
    msg = crud_message.send_room_message(db,curent_user.id,data)
    return msg

@router.get("/room/{room_id}",response_model=list[RoomMessageResponse],status_code=status.HTTP_200_OK)
def get_room_messages(room_id:int,db:Session = Depends(get_db),user:dict = Depends(get_current_user)):
    messages = crud_message.get_room_chat(db,room_id)
    return messages

@router.post("/team/send",response_model=TeamMessageResponse,status_code=status.HTTP_201_CREATED)
def send_team_message(data:TeamMessageCreate,db:Session = Depends(get_db),user:dict = Depends(get_current_user)):
    msg = crud_message.send_team_message(db,curent_user.id,data)
    return msg

@router.get("/team/{task_id}",response_model=list[TeamMessageResponse],status_code=status.HTTP_200_OK)
def get_team_messages(task_id:int,db:Session = Depends(get_db),user:dict = Depends(get_current_user)):
    messages = crud_message.get_team_messages(db,task_id)
    return messages
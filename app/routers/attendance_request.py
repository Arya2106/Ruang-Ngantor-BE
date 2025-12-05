from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.attendance_request import AttendanceRequestCreate, AttendanceRequestUpdate, AttendanceRequestRead
from app.crud import attendance_request as crud_attendance_request
from app.core.deps import get_current_user

router = APIRouter(
    prefix="/attendance_requests",
    tags=["Attendance Requests"],
)

@router.get("/",response_model=list[AttendanceRequestRead],status_code=status.HTTP_200_OK)
def read_attendance_requests(db:Session = Depends(get_db)):
    requests = crud_attendance_request.get_attendance_requests(db)
    return requests

@router.get("/my_requests",response_model=list[AttendanceRequestRead],status_code=status.HTTP_200_OK)
def read_my_requests(db:Session = Depends(get_db), user: dict = Depends(get_current_user)):
    requests = crud_attendance_request.get_my_requests(db, user.id)
    return requests

@router.post("/",response_model=AttendanceRequestRead,status_code=status.HTTP_201_CREATED)
def create_attendance_request(attendance_request_create:AttendanceRequestCreate, db:Session = Depends(get_db)):
    attendance_request = crud_attendance_request.create_attendance_request(db, attendance_request_create)
    return attendance_request

@router.post("/{request_id}/approve",response_model=AttendanceRequestRead,status_code=status.HTTP_200_OK)
def approve_attendance_request(request_id:int, db:Session = Depends(get_db)):
    attendance_request = crud_attendance_request.approve_attendance_request(db, request_id)
    return attendance_request

@router.put("/{request_id}",response_model=AttendanceRequestRead,status_code=status.HTTP_200_OK)
def update_attendance_request(request_id:int, attendance_request_update:AttendanceRequestUpdate, db:Session = Depends(get_db)):
    attendance_request = crud_attendance_request.update_attendance_request(db, request_id, attendance_request_update)
    return attendance_request

@router.delete("/{request_id}",status_code=status.HTTP_200_OK)
def delete_attendance_request(request_id:int, db:Session = Depends(get_db)):
    attendance_request = crud_attendance_request.delete_attendance_request(db, request_id)
    return attendance_request

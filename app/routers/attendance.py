from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from app.crud import attendance as crud_attendance
from app.database import get_db
from app.schemas.attendance import AttendanceRead,AttendanceCreate,AttendanceUpdate
from app.core.deps import get_current_user



router = APIRouter()

@router.get("/attendances",response_model=list[AttendanceRead],status_code=status.HTTP_200_OK)
def read_attendance(db:Session = Depends(get_db)):
    attendance = crud_attendance.get_attendance(db)
    return attendance

@router.get("/my_attendances",response_model=list[AttendanceRead],status_code=status.HTTP_200_OK)
def read_my_attendance(db:Session = Depends(get_db), user: dict = Depends(get_current_user)):
    attendance = crud_attendance.get_my_attendance(db, user.id)
    return attendance


@router.post("/attendance",response_model=AttendanceRead,status_code=status.HTTP_200_OK)
def create_attendance(attendance_create:AttendanceCreate,db:Session =Depends(get_db)):
    attendance = crud_attendance.create_attendance(db,attendance_create)
    return attendance

@router.put("/attendance/{attendance_id}",response_model=AttendanceRead,status_code=status.HTTP_200_OK)
def update_attendance(attendance_id:int,attendance_update:AttendanceUpdate,db:Session=Depends(get_db)):
    attendance = crud_attendance.update_attendance(db,attendance_id,attendance_update)
    return attendance

@router.delete("/attendance/{attendance_id}",status_code=status.HTTP_200_OK)
def delete_attendance(attendance_id:int,db:Session = Depends(get_db)):
    attendance = crud_attendance.delete_attendance(db,attendance_id)
    return attendance

@router.post("/attendance/scan_qr")
def scan_qr_route(data: dict, db: Session = Depends(get_db)):
    return crud_attendance.scan_qr_attendance(data, db)
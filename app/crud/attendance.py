from sqlalchemy.orm import Session
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceRead,AttendanceCreate,AttendanceUpdate
from datetime import datetime, date, time
from fastapi import HTTPException
from app.models import User, Attendance, Room, Room_Membership
from sqlalchemy.orm import joinedload


def get_attendance(db: Session):
    memberships = (
        db.query(Room_Membership)
        .options(
            joinedload(Room_Membership.user),
            joinedload(Room_Membership.room)
        )
        .all()
    )

    attendances = (
        db.query(Attendance)
        .options(
            joinedload(Attendance.user),
            joinedload(Attendance.room)
        )
        .all()
    )

    result = []

    for membership in memberships:
        user = membership.user
        default_room = membership.room

        # Ambil semua attendance user
        user_attendances = [
            att for att in attendances if att.user_id == user.id
        ]

        # ✔ Jika belum ada attendance → return no_details & room dari membership
        if not user_attendances:
            result.append({
                "id": None,
                "user": {
                    "id": user.id,
                    "fullname": user.fullname,
                    "username": user.username,
                    "role": user.role,
                    "created_at": user.created_at
                },
                "room": {
                    "id": default_room.id,
                    "name": default_room.name,
                },
                "attendance_date": None,
                "check_in": None,
                "check_out": None,
                "status": "no_details",
                "note": None,
            })
            continue

        # ✔ Jika ada attendance → room = att.room atau room membership
        for att in user_attendances:
            room_used = att.room or default_room

            result.append({
                "id": att.id,
                "user": {
                    "id": user.id,
                    "fullname": user.fullname,
                    "username": user.username,
                    "role": user.role,
                    "created_at": user.created_at
                },
                "room": {
                    "id": room_used.id,
                    "name": room_used.name,
                },
                "attendance_date": att.attendance_date,
                "check_in": att.check_in,
                "check_out": att.check_out,
                "status": att.status,
                "note": att.note,
            })

    return result

def get_my_attendance(db: Session, user_id: int):
    return db.query(Attendance)\
        .filter(Attendance.user_id == user_id)\
        .order_by(Attendance.attendance_date.desc())\
        .all()



def create_attendance(db:Session,attendance_create:AttendanceCreate):

    check_in_date = attendance_create.check_in.date()

    # Cek apakah user sudah absen di hari yang sama & ruangan yang sama
    existing = db.query(Attendance).filter(
        Attendance.user_id == attendance_create.user_id,
        Attendance.room_id == attendance_create.room_id,
        Attendance.attendance_date == check_in_date
    ).first()

    if existing :
        raise HTTPException(
            status_code = 400,
            detail = "User sudah absen di hari ini untuk ruangan ini."
        )
    
    if attendance_create.check_out and attendance_create.check_out < attendance_create.check_in :
        raise HTTPException(
            status_code = 400,
            detail = "Checkout tidak valid"
        )

    db_attendance = Attendance(
        user_id=attendance_create.user_id,
        room_id=attendance_create.room_id,
        attendance_date=check_in_date,
        check_in=attendance_create.check_in,
        check_out=attendance_create.check_out,
        status=attendance_create.status,
        note=attendance_create.note
    )
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance

def update_attendance(db:Session,attendance_id,attendance_update:AttendanceUpdate):
    attendance=db.query(Attendance).filter(Attendance.id == attendance_id).first()
    if not attendance:
        raise HTTPException(
            status_code=404,
            detail= "user not found"
        )
    if attendance_update.room_id:
        attendance.room_id = attendance_update.room_id
    if attendance_update.check_in:
        attendance.check_in = attendance_update.check_in
        attendance.attendance_date = attendance_update.check_in.date()
    if attendance_update.check_out:
        attendance.check_out = attendance_update.check_out
    if attendance_update.status:
        attendance.status = attendance_update.status
    if attendance_update.note:
        attendance.note = attendance_update.note
    
    db.commit()
    db.refresh(attendance)
    return attendance


def delete_attendance(db:Session,attendance_id:int):
    attendance = db.query(Attendance).filter(Attendance.id == attendance_id).first()
    if not Attendance:
        return None
    db.delete(attendance)
    db.commit()
    return attendance

def scan_qr_attendance(data: dict,db):
    user_id = data.get("id")

    if not user_id:
        raise HTTPException(
            status_code=400,
            detail="User qr user id not found"
        )
    
    membership = db.query(Room_Membership).filter(Room_Membership.user_id == user_id).first()

    if not membership:
        raise HTTPException(
            status_code=400,
            detail="User not found"
        )

    room_id = membership.room_id

    now = datetime.now()
    today = now.date()
    batas_telat = time(8, 30)

    status = "present"
    if now.time() > batas_telat:
        status = "late"

     # cek sudah scan hari ini?
    existing = db.query(Attendance).filter(
        Attendance.user_id == user_id,
        Attendance.room_id == room_id,
        Attendance.attendance_date == today 
    ).first()

    if existing:
        raise HTTPException(400,"User sudah absen hari ini")

    attendance_data = AttendanceCreate(
        user_id=user_id,
        room_id=room_id,
        attendance_date=today,
        check_in=now,
        check_out=None,
        status=status,
        note=None
    )

    created = create_attendance(db=db,attendance_create=attendance_data)

    return {
       "meesage":"Attendance created",
       "data":created
    }


from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime, time
from app.models.attendance import Attendance
from app.models.attendance import AttendanceRequest
from app.schemas.attendance_request import AttendanceRequestCreate, AttendanceRequestUpdate
from app.models.enums import AttendanceRequestStatus, AttedanceStatus
import logging
logging.basicConfig(level=logging.INFO)

def get_attendance_requests(db:Session):
    return db.query(AttendanceRequest).order_by(AttendanceRequest.created_at.desc()).all()

def get_my_requests(db:Session, user_id:int):
    return db.query(AttendanceRequest).filter(AttendanceRequest.user_id == user_id).order_by(AttendanceRequest.created_at.desc()).all()

def create_attendance_request(db:Session, attendance_request_create:AttendanceRequestCreate):
    db_request = AttendanceRequest(
        user_id=attendance_request_create.user_id,
        room_id=attendance_request_create.room_id,
        request_date=attendance_request_create.request_date,
        request_type=attendance_request_create.request_type,
        file_proof=attendance_request_create.file_proof,
        reason=attendance_request_create.reason,
        status="pending"
    )
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

def update_attendance_request(db:Session, request_id:int, attendance_request_update:AttendanceRequestUpdate):
    request = db.query(AttendanceRequest).filter(AttendanceRequest.id == request_id).first()
    if not request:
        raise HTTPException(
            status_code=404,
            detail="Attendance request not found"
        )
    if attendance_request_update.request_type:
        request.request_type = attendance_request_update.request_type
    if attendance_request_update.file_proof:
        request.file_proof = attendance_request_update.file_proof
    if attendance_request_update.reason:
        request.reason = attendance_request_update.reason
    if attendance_request_update.status:
        request.status = attendance_request_update.status
    
    db.commit()
    db.refresh(request)
    return request

def delete_attendance_request(db:Session, request_id:int):
    request = db.query(AttendanceRequest).filter(AttendanceRequest.id == request_id).first()
    if not request:
        return None
    db.delete(request)
    db.commit()
    return request

def approve_attendance_request(db: Session, request_id: int):
    # ambil request
    req = db.query(AttendanceRequest).filter(AttendanceRequest.id == request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Attendance request not found")

    if req.status != "pending":
        raise HTTPException(status_code=400, detail="Request has already been processed")

    # ubah status request menjadi approved
    req.status = "approved"

    # === DEBUG LOGGING ===
    logging.info("Raw req.request_type: %s", req.request_type)
    logging.info("Type of req.request_type: %s", type(req.request_type))

    # normalisasi request_type
    request_type_normalized = req.request_type.lower()

    try:
        status_value = AttedanceStatus(request_type_normalized).value
    except KeyError:
        status_value = AttedanceStatus.NO_DETAILS.value
        logging.warning("Invalid request_type '%s', fallback to NO_DETAILS", req.request_type)

    logging.info("Status value to insert/update Attendance: %s", status_value)

    # cek apakah attendance untuk tanggal tersebut sudah ada
    attendance = db.query(Attendance).filter(
        Attendance.user_id == req.user_id,
        Attendance.attendance_date == req.request_date
    ).first()

    if not attendance:
        # jika belum ada, buat baru
        attendance = Attendance(
            user_id=req.user_id,
            room_id=req.room_id,
            attendance_date=req.request_date,
            status="sick",
        )
        db.add(attendance)
        logging.info("Attendance created for user_id=%s on date=%s", req.user_id, req.request_date)
    else:
        # jika sudah ada, update status
        attendance.status = status_value
        logging.info("Attendance updated for user_id=%s on date=%s", req.user_id, req.request_date)

    # commit semua perubahan
    db.commit()

    # refresh objects
    db.refresh(req)
    db.refresh(attendance)

    return req

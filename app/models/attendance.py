from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum as sqlEnum,DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from app.database import Base
from app.models.enums import AttedanceStatus, AttendanceRequestStatus
from sqlalchemy import Date



class Attendance (Base):
    __tablename__ = "attendance"

    id = Column(Integer,primary_key=True,nullable=False)
    user_id = Column(ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    room_id = Column(ForeignKey("rooms.id",ondelete="CASCADE"),nullable=False)
    attendance_date = Column(Date, nullable=False)
    check_in = Column(DateTime,nullable=True)
    check_out = Column(DateTime,nullable=True)
    status = Column(sqlEnum(AttedanceStatus),nullable=False,default=AttedanceStatus.NO_DETAILS)
    note = Column(String(50),nullable=True,)

    user = relationship("User",back_populates="attendances")
    room = relationship("Room",back_populates="attendances")


class AttendanceRequest(Base):
    __tablename__ = "attendance_request"

    id = Column(Integer, primary_key=True)

    user_id = Column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    room_id = Column(ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)

    # ✅ DATE, bukan DateTime
    request_date = Column(Date, nullable=False)

    request_type = Column(String(20), nullable=False)    # sick | leave

    # ✅ BASE64 PHOTO
    file_proof = Column(Text, nullable=True)

    reason = Column(String(255), nullable=True)

    status = Column(
        sqlEnum(AttendanceRequestStatus),
        nullable=False,
        default=AttendanceRequestStatus.PENDING
    )

    created_at = Column(
        TIMESTAMP(timezone=True),
        nullable=False,
        server_default=text("now()")
    )

    updated_at = Column(
        TIMESTAMP(timezone=True),
        nullable=False,
        server_default=text("now()"),
        onupdate=text("now()")
    )
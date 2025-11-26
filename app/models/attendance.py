from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum as sqlEnum,DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from app.database import Base
from app.models.enums import AttedanceStatus



class Attendance (Base):
    __tablename__ = "attendance"

    id = Column(Integer,primary_key=True,nullable=False)
    user_id = Column(ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    room_id = Column(ForeignKey("rooms.id",ondelete="CASCADE"),nullable=False)
    check_in = Column(DateTime,nullable=True)
    check_out = Column(DateTime,nullable=True)
    status = Column(sqlEnum(AttedanceStatus),nullable=False,default=AttedanceStatus.NO_DETAILS)
    note = Column(String(50),nullable=True,)

    user = relationship("User",back_populates="attendances")
    room = relationship("Room",back_populates="attendances")
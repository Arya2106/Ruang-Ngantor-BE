from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum as sqlEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from app.database import Base
from app.models.messages import RoomMessages



class Room (Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

    room_membership = relationship("Room_Membership", back_populates="room", cascade="all, delete-orphan")
    attendances = relationship("Attendance",back_populates="room")
    assignments = relationship("TaskAssignments",back_populates="room")
    messages = relationship("RoomMessages", back_populates="room")

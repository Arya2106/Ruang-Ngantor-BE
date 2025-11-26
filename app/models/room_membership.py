from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum as sqlEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from app.database import Base
from .enums import MembershipRole




class Room_Membership (Base):
    __tablename__ = "room_membership"

    id = Column(Integer, primary_key=True, nullable=False)
    role_in_room = Column(sqlEnum(MembershipRole), nullable=False,default = MembershipRole.MEMBER)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    room_id = Column(Integer, ForeignKey("rooms.id", ondelete="CASCADE"), nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

    user = relationship("User", back_populates="room_membership")
    room = relationship("Room", back_populates="room_membership")
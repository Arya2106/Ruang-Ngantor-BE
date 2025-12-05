from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum as sqlEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from app.database import Base
from .enums import UserRole
import uuid




class User (Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False)
    foto = Column(String, nullable=True)
    fullname = Column(String, nullable=False)
    username = Column(String, nullable=False, unique=True)
    gmail = Column(String, nullable=True, unique=True)
    Birthday = Column(TIMESTAMP(timezone=True), nullable=True, server_default=text('now()'))
    password = Column(String, nullable=False)
    role = Column(sqlEnum(UserRole), nullable=False,default = UserRole.ANGGOTA)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

    qr_token = Column(String, unique=True, default=lambda: str(uuid.uuid4()))

    room_membership = relationship("Room_Membership", back_populates="user", cascade="all, delete-orphan")
    attendances = relationship("Attendance",back_populates="user")
    assignments = relationship("TaskAssignments",back_populates="user", cascade="all, delete-orphan")

        # ======== CHAT RELATIONSHIPS ========

    # 1. Group Room Chat
    room_messages = relationship(
        "RoomMessages",
        back_populates="user"
    )

    # 2. Personal Chat (Direct Message)
    sent_personal_messages = relationship(
        "PersonalMessage",
        foreign_keys="PersonalMessage.sender_id"
    )

    received_personal_messages = relationship(
        "PersonalMessage",
        foreign_keys="PersonalMessage.receiver_id"
    )

    # 3. Team Chat (berdasarkan task_id)
    team_messages = relationship(
        "TeamMessage",
        back_populates="user"
    )



    
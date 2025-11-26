from sqlalchemy import Column,String,Integer,Boolean,ForeignKey,Enum as sqlEnum
from sqlalchemy.orm import relationship
from app.models.enums import TaskStatus
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from app.database import Base

class TaskAssignments (Base):
    __tablename__ = "task_assignments"

    id = Column(Integer,primary_key=True,nullable=False)
    user_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    task_id = Column(Integer,ForeignKey("tasks.id",ondelete="CASCADE"),nullable=False)
    room_id = Column(Integer,ForeignKey("rooms.id",ondelete="CASCADE"),nullable=False)

    user = relationship("User",back_populates="assignments")
    task = relationship("Tasks",back_populates="assignments")
    room = relationship("Room",back_populates="assignments")
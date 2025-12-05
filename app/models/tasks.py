from sqlalchemy import Column,String,Integer,Boolean,ForeignKey,Enum as sqlEnum
from sqlalchemy.orm import relationship
from app.models.enums import TaskStatus
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from app.database import Base

class Tasks (Base):
    __tablename__ = "tasks"

    id = Column(Integer,primary_key=True,nullable=False)
    title = Column(String(50),nullable=False)
    status = Column(sqlEnum(TaskStatus),nullable=True,default=TaskStatus.TODO)
    description = Column(String(200),nullable=True)

    assignments = relationship("TaskAssignments",back_populates="task" ,cascade="all, delete-orphan")
    team_messages = relationship("TeamMessage",back_populates="task")
from sqlalchemy.orm import Session
from app.models.tasks import Tasks
from app.schemas.tasks import TaskRead,TaskCreate,TaskUpdate
from datetime import datetime, date, time
from fastapi import HTTPException


def get_task(db:Session):
    return db.query(Tasks).all()

def create_task(db:Session,task_create:TaskCreate):
    task = Tasks(
        title = task_create.title,
        status = task_create.status,
        description = task_create.description
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def update_task(db:Session,task_update:TaskUpdate,task_id:int):
    task = db.query(Tasks).filter(Tasks.id == task_id).first()
    if not task:
        raise HTTPException(
            status_code= 404,
            detail = "not found"
        )
    if task_update.title:
        task.title = task_update.title
    if task_update.status:
        task.status = task_update.status
    if task_update.description:
        task.description = task_update.description
    db.commit()
    db.refresh(task)
    return task

def delete_task(db:Session,task_id:int):
    task = db.query(Tasks).filter(Tasks.id == task_id).first()
    if not task:
        raise HTTPException(
            status_code = 404,
            detail = "not found"
        )
    db.delete(task)
    db.commit()
    return


from sqlalchemy.orm import Session
from app.models.task_assignments import TaskAssignments
from app.schemas.task_assignments import TaskAssignmentsRead,TaskAssignmentCreate,TaskAssignmentUpdate
from datetime import datetime, date, time
from fastapi import HTTPException

def get_task_assignments(db:Session):
    return db.query(TaskAssignments).all()

def create_task_assignment(db:Session,task_assignments_create:TaskAssignmentCreate):

    existing = db.query(TaskAssignments).filter(
        TaskAssignments.user_id == task_assignments_create.user_id,
        TaskAssignments.task_id == task_assignments_create.task_id,
        TaskAssignments.room_id == task_assignments_create.room_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Task assignment already exists for this user, task, and room"
        )

    task_assignments=TaskAssignments(
        user_id = task_assignments_create.user_id,
        task_id = task_assignments_create.task_id,
        room_id = task_assignments_create.room_id
    )
    db.add(task_assignments)
    db.commit()
    db.refresh(task_assignments)
    return task_assignments

def update_task_assigment(db:Session,task_assignments_update:TaskAssignmentUpdate,task_assignments_id:int):
    task_assignments = db.query(TaskAssignments).filter(TaskAssignments.id == task_assignments_id).first()
    if not task_assignments:
        raise HTTPException(
            status_code = 404,
            detail = "not found"
        )
    if task_assignments_update.user_id:
        task_assignments.user_id = task_assignments_update.user_id
    if task_assignments_update.task_id:
        task_assignments.task_id = task_assignments_update.task_id
    if task_assignments_update.room_id:
        task_assignments.room_id = task_assignments_update.room_id
    db.commit()
    db.refresh(task_assignments)
    return task_assignments

def delete_task_assignments(db:Session,task_assignments_id:int):
    task_assignments = db.query(TaskAssignments).filter(TaskAssignments.id == task_assignments_id).first()
    if not task_assignments:
        raise HTTPException(
            status_code = 404,
            detail = "not found"
        )
    db.delete(task_assignments)
    db.commit()
    return
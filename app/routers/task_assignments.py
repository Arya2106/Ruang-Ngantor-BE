from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session
from app.models.task_assignments import TaskAssignments
from app.schemas.task_assignments import TaskAssignmentsRead,TaskAssignmentCreate,TaskAssignmentUpdate
from app.crud import task_asignments as crud_task_assignments
from app.database import get_db

router = APIRouter()


@router.get("/task_assignments",response_model=list[TaskAssignmentsRead],status_code=status.HTTP_200_OK)
def read_task_assigments(db:Session = Depends(get_db)):
    task_assigmennts = crud_task_assignments.get_task_assignments(db)
    return task_assigmennts

@router.post("/task_assignment",response_model=TaskAssignmentsRead,status_code=status.HTTP_201_CREATED)
def create_task_assignment(task_assignment_create:TaskAssignmentCreate,db:Session = Depends(get_db)):
    task_assignment = crud_task_assignments.create_task_assignment(db,task_assignment_create)
    return task_assignment

@router.put("/task_assignment/{task_assigment_id}",response_model=TaskAssignmentsRead,status_code=status.HTTP_200_OK)
def update_task_assigment(task_assigment_id:int,task_assignment_update:TaskAssignmentUpdate,db:Session = Depends(get_db)):
    task_assigment = crud_task_assignments.update_task_assigment(db,task_assignment_update,task_assigment_id)
    return task_assigment

@router.delete("/task_assignment/{task_assigment_id}",status_code=status.HTTP_200_OK)
def delete_task_assignments(task_assigment_id:int,db:Session = Depends(get_db)):
    task_assigment = crud_task_assignments.delete_task_assignments(db,task_assigment_id)
    return task_assigment

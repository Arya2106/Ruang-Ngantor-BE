from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from app.models.tasks import Tasks
from app.crud import task as crud_task
from app.schemas.tasks import TaskRead,TaskUpdate,TaskCreate
from app.database import get_db

router = APIRouter()

@router.get("/tasks",response_model=list[TaskRead],status_code=status.HTTP_200_OK)
def get_task(db:Session = Depends(get_db)):
    tasks = crud_task.get_task(db)
    return tasks

@router.post("/task",response_model=TaskRead,status_code=status.HTTP_201_CREATED)
def create_task(create_task:TaskCreate,db:Session = Depends(get_db)):
    task = crud_task.create_task(db,create_task)
    return task

@router.put("/task/{task_id}",response_model=TaskRead,status_code=status.HTTP_200_OK)
def update_task(task_id:int,update_task:TaskUpdate,db:Session = Depends(get_db)):
    task = crud_task.update_task(db,update_task,task_id)
    return task

@router.delete("/task/{task_id}",status_code=status.HTTP_200_OK)
def delete_task(task_id:int,db:Session=Depends(get_db)):
    task = crud_task.delete_task(db,task_id)
    return task




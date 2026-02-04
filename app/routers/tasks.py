# APIRouter is a tool in FastAPI that allows you to organize your API endpoints (routes) into separate, modular files.
# Depends is a dependency injection tool in FastAPI.
from fastapi import APIRouter, Depends, HTTPException

# Import Session to represents an active connection to the database, used to query or modify data.
from sqlalchemy.orm import Session

# Import the dependency function that provides a database session.
from app.database import get_db

# Import the SQLAlchemy model class that represents the students table.
from app.models import users

# Import the pydantic model for data validation and serialization
from app.schemas import *

# Import FastAPI's HTTP status codes for clear and readable response handling.
from fastapi import status

# Import List for type annotations
from typing import List

# Provides database operations
from app.CRUD import task_crud

# Create a router that handles all endpoints related to Tasks
router = APIRouter(prefix="/tasks", tags=["Tasks"])
# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.post("/add_task", response_model=Message)
# Endpoint to add new task
def add_new_task(task: TaskIn, db:Session = Depends(get_db)):
    # check if task exists if yes leave it empty in the variable new_task
    new_task = task_crud.add_task(
        db,
        workspace_id= task.workspace_id,
        task_name= task.task_name,
        description= task.description,
        completed= task.completed
    )
    # If task exists return 422 error message 
    # If not return a success message
    if not new_task:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Task already registered")
    return {"message" : "Task added successfuly"}

# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.get("/find_tasks/{workspace_id}", response_model=List[TasksOut])
# Endpoint find  task by workspace id
def find_tasks(workspace_id: int, db: Session = Depends(get_db)):
    # check if task available
    available = task_crud.get_all_tasks_in_workspace(db, workspace_id)
    # If no taskes found  return 404 error message 
    # If not return tasks 
    if not available:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No tasks in this workspace")
    return available

# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.patch("/update_tasks/{id}", response_model=Message)
# Endpoint update task status
def update_task(id: int, task_status: str, db: Session = Depends(get_db)):
    #check if task is updated if not update task status
    update = task_crud.Update_task_status(db, id, task_status)

    # If there is no task return 404 error message
    if not update:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No tasks in this workspace")
    
    # if task_status is given not "completed" return 422 error message 
    if update == "Task only can be updated":
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Only 'completed' is allowed")
    
    # if task_status already "completed" return 409 error message 
    if update == 'ALREADY_COMPLETED':
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Task already completed")
    return {"message" : "Task Updated successfuly"}


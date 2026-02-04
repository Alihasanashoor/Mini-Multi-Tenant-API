# Import the SQLAlchemy Session class for managing database interactions
from sqlalchemy.orm import Session

# Import ORM models representing database tables: Student, Staff, and Courses
from app.models import *

# Import SQL functions from SQLAlchem
from sqlalchemy import func

# Import tasks data access layer
from app.repository import tasks_repository

# add new task
def add_task(
        db:Session, workspace_id:int, task_name:str, description:str,
        completed: str,
        ):
    # check repository if the task exist
    existing_task= tasks_repository.check_task(db, task_name)
    # If the user already exists, return None
    # The API layer is responsible for returning the appropriate error response
    if existing_task:
        return None
    
    new_task = Tasks(
        workspace_id = workspace_id,
        task_name = task_name,
        description = description,
        completed = completed
    )
     # Add user to the session
    db.add(new_task)
    # Persist changes to the database
    db.commit()
    # Refresh the instance to load generated fields
    db.refresh(new_task)
    # Return the newly created user
    return new_task

# get all task in one workspace
def get_all_tasks_in_workspace(db: Session, workspace_id: int):
    
    tasks_in_workspace= db.query(Tasks, Workspace
                                 ).join(Workspace, Workspace.id == Tasks.workspace_id
                                 ).filter(Tasks.workspace_id == workspace_id).all()
    
    if not tasks_in_workspace:
        return []
    
    return[
        {
            "task_id":      task.id,
            "task_name":    task.task_name,
            "workspace_id": workspace.id,
            "workspace_name": workspace.name,
            "createdAt":    workspace.createdAt,
            "completed":    task.completed
        }
        for task, workspace in tasks_in_workspace
    ]

# Update task completed
def Update_task_status(db: Session, id: int, task_status: str ):
    # check if the task exist
    task = db.query(Tasks).filter(Tasks.id == id).first()
    # If the task dose not exists, return None
    # The API layer is responsible for returning the appropriate error response
    if not task:
        return []
    
    # if task_status is given not "completed" return a message then handle it in API layer
    if task_status != "completed":
        return "Task only can be updated"
        # if task_status already "completed" return a message then handle it in API layer
    if task.completed == "completed":
        return "ALREADY_COMPLETED"
    
    # Update task status
    task.completed = task_status
    # insert time to completedAt
    task.completedAt = func.now()

    # Persist changes to the database
    db.commit()
    # Refresh the instance to load generated fields
    db.refresh(task)
    # Return the newly updated task
    return task
    


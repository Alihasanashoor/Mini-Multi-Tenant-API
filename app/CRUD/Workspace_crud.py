# Import the SQLAlchemy Session class for managing database interactions
from sqlalchemy.orm import Session

# Import ORM models representing database tables: Student, Staff, and Courses
from app.models import *

# Import tasks data access layer
from app.repository import Workspace_repository

# Retrieve all Workspaces from Workspace table
def get_workspaces(db: Session):
    return db.query(Workspace).all()

def add_workspace(db: Session, name: str):
    # check repository if the workspace exist 
    existing_workspace = Workspace_repository.check_workspace(db,name)
    # If the workspace already exists, return None
    # The API layer is responsible for returning the appropriate error response
    if existing_workspace:
        return None
    
    # create a new workspace ORM object
    workspace = Workspace(
        name = name
    )

     # Add user to the session
    db.add(workspace)
    # Persist changes to the database
    db.commit()
    # Refresh the instance to load generated fields
    db.refresh(workspace)
    # Return the newly created user
    return workspace

def add_user_to_workspace(db: Session, workspace_id: int ,user_id:int):
    # check repository if the user exist in workspace
    existing_user= Workspace_repository.check_user_in_Workspace(db, user_id)
    # If the user already exists, return None
    # The API layer is responsible for returning the appropriate error response
    if existing_user:
        return None
    
    # create a new user ORM object
    user = workspace_users(
        workspace_id = workspace_id,
        user_id = user_id
    )
    # Add user to the session
    db.add(user)
    # Persist changes to the database
    db.commit()
    # Refresh the instance to load generated fields
    db.refresh(user)
    # Return the newly created user
    return user

    



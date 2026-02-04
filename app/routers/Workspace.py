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
from app.CRUD import Workspace_crud 

# Create a router that handles all endpoints related to workspaces
router= APIRouter(prefix="/workspaces", tags=["Workspaces"])

# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.post("/add_workspace", response_model=Message)
# Endpoint to add workspace
def add_workspaces(new_workspace: workspacesIn, db: Session =Depends(get_db)):
    # check if workspace if yes save it in the variable workspace
    workspace = Workspace_crud.add_workspace(
        db, 
        name= new_workspace.name
    )
    # If workspace exists return 422 error message 
    # If not return a success message
    if not workspace:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail= "workspace already exists")
    return {"message" : "workspace added successfuly"}



# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.get("/get_workspace", response_model=List[workspacesOut])
# Endpoint to return all workspaces
def get_all_workspaces(db: Session = Depends(get_db)):
    # Get all workspaces
    workspaces = Workspace_crud.get_workspaces(db)
    # If empty return an 404 error message
    if not workspaces:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No workspaces found")
    return workspaces


# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.post("/user_to_workspace", response_model=Message)
# Endpoint to add new user to workspace
def add_user_to_workspace(user_workspace:workspace_usersIN, db: Session = Depends(get_db)):
    # check if user exists in workspace if yes save it in the variable new_user_workspace
    new_user_workspace = Workspace_crud.add_user_to_workspace(
        db,
        workspace_id= user_workspace.workspace_id,
        user_id= user_workspace.user_id
    )
    # If user exists return 422 error message 
    # If not return a success message
    if not new_user_workspace:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="User already in workspace")
    return {"message" : "User added successfuly to workspace"}


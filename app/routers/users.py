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
from app.CRUD import user_crud 


# Create a router that handles all endpoints related to Users
router= APIRouter(prefix="/users", tags=["Users"])

# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.get("/get_users", response_model=List[UsersOut])

# Endpoint to return all users
def get_all_users(db: Session = Depends(get_db)):
    # get all users
    users = user_crud.get_users(db)
    # If empty return an 404 error message
    if not users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No users registered at the moment")
    return users


# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.post("/add_user", response_model=Message)
# Endpoint to add new user
def add_new_user(user: UserIn ,db: Session = Depends(get_db)):
    # check if user exists if yes leave it empty the variable new_user
    new_user = user_crud.add_user(
        db,
        name= user.name,
        email= user.email
    )
    # If user exists return 422 error message 
    # If not return a success message
    if not new_user:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Email already registered")
    return {"message" : "User added successfuly"}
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

# Provides database operations
from app.CRUD import summary_crud

# Create a router that handles all endpoints related to students
router = APIRouter(prefix="/summary", tags=["Summary"])
# route decorator to tell FastAPI that the next function will handle a specific HTTP request
@router.get("/get_summary", response_model=summaryOut)

# Endpoint to return summary
def get_summary(db: Session = Depends(get_db)):
    return summary_crud.get_summary_count(db) 



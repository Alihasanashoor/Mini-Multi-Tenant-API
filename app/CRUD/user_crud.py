# Import the SQLAlchemy Session class for managing database interactions
from sqlalchemy.orm import Session

# Import ORM models representing database tables: Student, Staff, and Courses
from app.models import *

# Import tasks data access layer
from app.repository import user_repository

# Retrieve all users from users table
def get_users(db: Session):
    return db.query(users).all()

# Create a new user
def add_user(db: Session, name:str, email: str):
    # check repository if the user exist 
    existing_user=user_repository.check_existing_user(db, email)
    # If the user already exists, return None
    # The API layer is responsible for returning the appropriate error response
    if existing_user:
        return None
    
    # create a new user ORM object
    user = users(
        name = name,
        email = email
    )

    # Add user to the session
    db.add(user)
    # Persist changes to the database
    db.commit()
    # Refresh the instance to load generated fields
    db.refresh(user)
    # Return the newly created user
    return user



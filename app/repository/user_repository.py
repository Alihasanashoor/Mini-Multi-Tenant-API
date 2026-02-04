# Import ORM models representing database tables: Student, Staff, and Courses
from app.models import *
# Import the SQLAlchemy Session class for managing database interactions
from sqlalchemy.orm import Session

# check if email exisits 
def check_existing_user(db: Session, email: str):
    # Query the users table
    existing_user = db.query(users).filter(users.email == email).first()
    return existing_user



# Import the SQLAlchemy Session class for managing database interactions
from sqlalchemy.orm import Session

# Import ORM models representing database tables: Student, Staff, and Courses
from app.models import *


# Retrieve counts for summaries
def get_summary_count(db: Session):
    # Count total
    users_count =db.query(users).count()
    workspaces_count = db.query(Workspace).count()
    tasks_count = db.query(Tasks).count()
    task_completed = db.query(Tasks).filter(Tasks.completed == "completed").count()
    task_pending = db.query(Tasks).filter(Tasks.completed == "pending").count()

    # Return the values
    return{
        "users": users_count,
        "workspaces": workspaces_count,
        "tasks": tasks_count,
        "task_completed": task_completed,
        "task_pending": task_pending
        }
    

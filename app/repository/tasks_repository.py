# Import ORM models representing database tables: Student, Staff, and Courses
from app.models import Tasks, Workspace
# Import the SQLAlchemy Session class for managing database interactions
from sqlalchemy.orm import Session

# check if task exisits, it can exisit just not the same name ex(task & task 2)
def check_task(db: Session, name: str):
    existing_task = db.query(Tasks).filter(Tasks.task_name == name).first()
    return existing_task



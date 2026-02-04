# Import ORM models representing database tables: Student, Staff, and Courses
from app.models import *
# Import the SQLAlchemy Session class for managing database interactions
from sqlalchemy.orm import Session

# check if workspace exisits, it can exisit just not the same name ex(workspace & workspace 2)
def check_workspace(db: Session, name:str):
    existing_workspace = db.query(Workspace).filter(Workspace.name == name).first()
    return existing_workspace

# check if user exisits in workspace
def check_user_in_Workspace(db: Session, user_id: int):
    existing_user_in_workspace = db.query(workspace_users).filter(
        workspace_users.user_id == user_id
    ).first()
    return existing_user_in_workspace


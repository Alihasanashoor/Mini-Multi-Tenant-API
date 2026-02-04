# Import BaseModel used for data validation and serialization
# Import ConfigDict to configure Pydantic model.

from pydantic import BaseModel, field_validator,EmailStr

from datetime import datetime

class UsersOut(BaseModel):
    """Schema for returning users."""
    id: int
    name: str
    createdAt: datetime

    class config: 
        # Allows compatibility with SQLAlchemy ORM models
        from_attributes= True

class UserIn(BaseModel):
    """Schema for creating a new user."""
    name: str
    email: EmailStr # Validates email format

    # Validate name that contains be first name and last name
    @field_validator("name")
    @classmethod
    def name_must_have_two_word(cls, value:str) -> str:
        parts= value.strip().split()

        if len(parts) < 2:
            raise ValueError("Frist name and last name must be included")
        return value

# For returning only message
class Message(BaseModel):
    message: str

class workspacesOut(BaseModel):
    """Schema for returning all workspaces."""
    id: int
    name: str
    createdAt: datetime

    class config: 
        # Allows compatibility with SQLAlchemy ORM models
        from_attributes= True

class workspacesIn(BaseModel):
    """Schema for creating a new workspace."""
    name: str


class workspace_usersIN(BaseModel):
    """Schema for add user in a new workspace."""
    user_id: int
    workspace_id: int


class TaskIn(BaseModel):
    """Schema for creating a new task."""
    workspace_id: int
    task_name: str
    description: str
    completed: str = "pending"
    
class TasksOut(BaseModel):
    """Schema for returning a task."""
    task_id: int
    task_name: str
    workspace_id: int
    workspace_name: str
    createdAt: datetime
    completed: str

    class config: 
        # Allows compatibility with SQLAlchemy ORM models
        from_attributes= True

class summaryOut(BaseModel):
    """Schema for returning summary."""
    users: int
    workspaces: int
    tasks: int
    task_completed: int
    task_pending: int

    class config: 
        # Allows compatibility with SQLAlchemy ORM models
        from_attributes= True
    
        

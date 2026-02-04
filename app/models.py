# ORM models
from sqlalchemy.orm import Mapped, mapped_column, relationship
# Import everything in sqlalchemy
from sqlalchemy import*

# Import Base (SQLAlchemy declarative base) and engine/session.
from app.database import Base

# Import SQL functions from SQLAlchem
from sqlalchemy import func


# create tables models
class users(Base):
    # Name the table in the database
    __tablename__ = "users"

    # python attribute same as the database column names
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True, name="id")
    name: Mapped[str] = mapped_column(String(100), nullable= False, unique=False, name="name")
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, name="email")
    createdAt: Mapped[DateTime] = mapped_column(DateTime, nullable=False, default=func.now(), name="createdAt")

    # Relationship back to workspace_users
    user_workspace_id: Mapped[list["workspace_users"]] = relationship("workspace_users", back_populates="user")

class Workspace(Base):
    # Name the table in the database
    __tablename__ = "Workspace"

    # python attribute same as the database column names
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True, name="id")
    name: Mapped[str] = mapped_column(String(100), nullable= False, unique=True, name="name")
    createdAt: Mapped[DateTime] = mapped_column(DateTime, nullable=False, default=func.now(), name="createdAt")
    
    # Relationship back to Task
    Task_workspace: Mapped[list["Tasks"]] = relationship("Tasks", back_populates="workspace")
    # Relationship back to workspace_users
    user_workspace: Mapped[list["workspace_users"]] = relationship("workspace_users", back_populates="id_workspace")


class Tasks(Base):
    # Name the table in the database
    __tablename__ = "Tasks"

    # python attribute same as the database column names
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True, name="id")
    workspace_id: Mapped[int] = mapped_column(Integer, ForeignKey("Workspace.id"), nullable=False)
    task_name: Mapped[str] = mapped_column(String(100), nullable= False, unique=False, name="task_name")
    description: Mapped[str] = mapped_column(String(255), nullable=False, unique=False, name="description")
    createdAt: Mapped[DateTime] = mapped_column(DateTime, nullable=False, default=func.now(), name="createdAt")
    completed: Mapped[str] = mapped_column(Enum('completed', 'pending', name="completed"), nullable=False, default="pending")
    completedAt: Mapped[DateTime] = mapped_column(DateTime, nullable=True, name="completedAt")

    # Relationship back to Workspace
    workspace = relationship("Workspace", back_populates="Task_workspace")


class workspace_users(Base):
    # Name the table in the database
    __tablename__ = "workspace_users"

    # python attribute same as the database column names
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True, name="id")
    workspace_id: Mapped[int] = mapped_column(Integer, ForeignKey("Workspace.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    joinedAt: Mapped[DateTime] = mapped_column(DateTime, nullable=False, default=func.now(), name="joinedAt")

    # Relationship back to Workspace
    id_workspace = relationship("Workspace", back_populates="user_workspace")
    # Relationship back to users
    user= relationship("users", back_populates="user_workspace_id")











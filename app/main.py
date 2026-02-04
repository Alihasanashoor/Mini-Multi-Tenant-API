# Import FastAPI class to create the API app
from fastapi import FastAPI

# Import routers for different parts of the application
from app.routers import users, Workspace, tasks, summary

# Create a FastAPI instance,
app = FastAPI()
# Routes related to users
app.include_router(users.router)
# Routes related to workspace
app.include_router(Workspace.router)
# Routes related to tasks
app.include_router(tasks.router)
# Routes related to tasks
app.include_router(summary.router)

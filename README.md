# Mini Multi-Tenant Workspace API

***Track Chosen***

Track 1: Backend API Engineer

---

## Project Overview

This project is a RESTful API for a lightweight multi-tenant workspace and task management system.

### The API supports:
- Managing users
- Creating workspaces
- Assigning users to workspaces
- Managing tasks within workspaces
- Aggregated system summary statistics


---

## Tech Stack Used

- Backend Framework: FastAPI (Python)
- Database: MySQL 8.0
- ORM: SQLAlchemy
- Containerization: Docker & Docker Compose
- Environment Configuration: Docker environment variables

## Database Design

- Users : global users
- Workspaces : tenant containers
- Workspace Users : one-to-many relationship associates users with a single workspace
- Tasks : tasks belonging to a workspace

---

## API Endpoints
#### Users
    GET/users/get_users - Get all users

    POST/users/add_user - Add new user

#### Workspaces
    POST/workspaces/add_workspace - Add workspace

    GET/workspaces/get_workspace - Get all workspaces

    POST/workspaces/user_to_workspace - Add user to workspace

#### Tasks

    POST/tasks/add_task - Add new task

    GET/tasks/find_tasks/{workspace_id} - Find tasks in workspace

    Patch /tasks/update_tasks/{id} - Update task status

####  Summary
    GET/summary/get_summary - Get Summary
---
## Setup and Run Instructions

- Docker must be installed

#### Clone the Repository
    git clone <your-repository-link>
    cd Mini-Multi-Tenant-API


Build and Run the Application
    
    docker compose up --build

---

## Access the API

    http://127.0.0.1:8000/docs

---

## Notes

- MySQL was used as the database and run locally using Docker. This choice was made because I am already comfortable working with MySQL, allowing me to focus on correct API design and implementation rather than learning a new database (SQLite) for this task.

- The project was fully containerized using Docker to provide a consistent and reproducible local development environment.

- AI tools were used selectively as a learning and support aid in the following areas:

- Debugging errors that were not immediately clear and required guidance to understand the root cause.

- Reviewing and validating the database design early to ensure correctness and avoid structural issues later in development.

- Assisting with FastAPI setup when encountering configuration issues unfamiliar to me.

- Supporting Docker setup, as this is my first time containerizing a Python project (I previously containerized PHP projects).
- Also in README

## Important

AI assistance was used strictly as a learning and support tool. I did not copy or use any AI-generated code without fully understanding it first. All code included in this project was reviewed, adapted, and written with a clear understanding of its purpose and behavior. 

I also referred to my past projects for clarity and knowledge refresh where applicable


# Import create_engine from SQLAlchemy to create a database engine.
from sqlalchemy import create_engine

# Import declarative_base to define database tables (ORM models) as python classes.
from sqlalchemy.ext.declarative import declarative_base

# Import sessionmaker to create database sessions for executing SQL operations.
from sqlalchemy.orm import sessionmaker

# Import the database connection URL from the configuration settings.
from app.config.settings import DATABASE_URL

# Create a core connection to the database (SQLAlchemy database engine) using the DATABASE_URL.
engine = create_engine(DATABASE_URL)

# Create a database session.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Creates a base class for all ORM models.
Base = declarative_base()

def get_db():
    # Creates a new SQLAlchemy Session.
    db = SessionLocal()
    try:
        # Returns the session to whoever calls get_db()
        yield db
    finally:
        # Ensures that the session is always closed after use
        db.close()

from fastapi import FastAPI

from app.database.connection import (
    Base,
    engine
)

# Import Models
from app.models.user import User

# Import Router
from app.routers import user


# Create Database Tables
Base.metadata.create_all(bind=engine)


# Create FastAPI App
app = FastAPI(
    title="Python CRUD API",
    description="Beginner Friendly FastAPI CRUD Project",
    version="1.0.0"
)


# Home API
@app.get("/")
def home():

    return {
        "message": "Welcome to Python CRUD API",
        "status": "success"
    }


# Health Check API
@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# Include User Router
app.include_router(
    user.router,
    prefix="/api/v1"
)
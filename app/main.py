from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import router
from app.database.database import engine
from app.database.base import Base


app = FastAPI(
    title="LogiMail AI",
    description="AI Email Intelligence System",
    version="1.0"
)


# Create database tables
Base.metadata.create_all(bind=engine)


# API Routes
app.include_router(router)


# Static files
app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)
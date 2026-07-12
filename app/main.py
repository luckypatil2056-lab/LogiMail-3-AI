from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import router
from app.core.config import BASE_DIR, settings
from app.core.logger import logger
from app.database.database import engine
from app.database.migrations import initialize_database


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database(engine)
    logger.info("%s %s started", settings.APP_NAME, settings.APP_VERSION)
    yield


app = FastAPI(
    title=settings.APP_NAME,
    description="Rule-based logistics email classification and action assistant",
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.include_router(router)
app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "app" / "static")),
    name="static",
)

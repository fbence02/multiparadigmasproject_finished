import logging
from fastapi import FastAPI
from contextlib import asynccontextmanager
from .database import Base, engine
from .filler import fill_appointments
from .api import router

from tasks.scheduler import start_scheduler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Rendszer indítása...")

    Base.metadata.create_all(bind=engine)
    fill_appointments()

    try:
        start_scheduler()
    except Exception as e:
        logger.error(f"Scheduler hiba: {e}")

    yield

    logger.info("Rendszer leállítása...")


app = FastAPI(lifespan=lifespan)
app.include_router(router)

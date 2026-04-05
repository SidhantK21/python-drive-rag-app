from fastapi import FastAPI
from src.utils.logger import logger
from src.modules.query.routes.query_router import query_router
from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.dal.database_client import engine, Base
from src.dal import models 

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

app.include_router(query_router)




@app.get("/health")
def health():
    logger.info("Health check called")
    return {"status": "ok"}

@app.get("/test-logger")
def test_logger():
    logger.debug("This is a DEBUG message")
    logger.info("This is an INFO message")
    logger.warning("This is a WARNING message")
    logger.error("This is an ERROR message")
    return {"message": "Logger test complete — check logs/app.log and logs/error.log"}

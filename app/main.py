from fastapi import FastAPI
from app.api.v1.reward import router as reward_router
from app.core.logging_config import setup_logging

logger = setup_logging()

app = FastAPI()

@app.get("/")
def home():
    logger.info("Health check endpoint called")
    return {"message": "Reward Engine Running"}

app.include_router(reward_router, prefix="/v1")

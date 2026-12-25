from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.config import settings
from app.database import engine, Base
from app import models

@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.begin() as conn:
        Base.metadata.create_all(conn)
    yield

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="AI-Powered insurance lead automation",
    lifespan=lifespan
)

@app.get("/")
def home():
    return {
        "message": "Insurance Ai agent is runnning"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
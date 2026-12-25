from fastapi import FastAPI

from app.config import settings

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="AI-Powered insurance lead automation"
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
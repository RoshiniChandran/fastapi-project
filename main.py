from fastapi import FastAPI
from core.config import Config

app = FastAPI(title=Config.PROJECT_NAME, description=Config.PROJECT_DESCRIPTION, version=Config.PROJECT_VERSION)

@app.get("/")
async def home():
    return {"message": "Welcome to the AI Project Backend!"}


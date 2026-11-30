
from fastapi import FastAPI
from app.routers import game

app = FastAPI(
    title="LOLgorithm API",
    description="A programming and technology entertainment platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to LOLgorithm!"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "application": "LOLgorithm"
    }


app.include_router(game.router)


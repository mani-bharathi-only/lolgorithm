
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routers import game, pages


BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="LOLgorithm API",
    description="Programming and technology entertainment platform",
    version="1.0.0"
)

# Serve CSS and JavaScript files
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

# Register website routes
app.include_router(pages.router)

# Register game API routes
app.include_router(game.router)


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "application": "LOLgorithm"
    }

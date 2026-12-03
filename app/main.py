
from pathlib import Path
from fastapi import FastAPI, Depends
from fastapi.staticfiles import StaticFiles
from app.routers import game, pages
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.routers import users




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

@app.get("/api/health/database")
def database_health(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "status": "connected",
        "database": "MySQL"
    }

app.include_router(users.router)
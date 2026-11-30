
from fastapi import APIRouter

router = APIRouter(
    prefix="/api/game",
    tags=["Game"]
)


@router.get("/today")
def get_today_game():
    return {
        "message": "Today's game is ready!",
        "game_status": "active",
        "maximum_attempts": 5
    }


@router.post("/guess")
def submit_guess():
    return {
        "message": "Guess submitted successfully"
    }


@router.get("/result")
def get_game_result():
    return {
        "message": "Game result retrieved",
        "status": "playing"
    }

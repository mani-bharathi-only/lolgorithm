
from fastapi import APIRouter, HTTPException

from app.schemas.game import GuessRequest, GuessResponse


router = APIRouter(
    prefix="/api/game",
    tags=["Game"]
)


# Temporary game configuration
SECRET_NUMBER = 50
MAX_ATTEMPTS = 5

attempts = 0
game_status = "playing"


# Determine how close the player's guess is
def get_proximity_hint(distance: int) -> str:

    if distance <= 5:
        return "Very close! You're almost there!"

    elif distance <= 10:
        return "You're getting close! Keep trying."

    else:
        return "Not quite close yet. Keep searching!"


# Get today's game
@router.get("/today")
def get_today_game():

    return {
        "message": "Today's game is ready!",
        "maximum_attempts": MAX_ATTEMPTS,
        "remaining_attempts": MAX_ATTEMPTS - attempts,
        "game_status": game_status
    }


# Submit a guess
@router.post("/guess", response_model=GuessResponse)
def submit_guess(data: GuessRequest):

    global attempts, game_status

    # Check whether the game has already finished
    if game_status != "playing":

        raise HTTPException(
            status_code=409,
            detail="This game has already finished."
        )

    # Count the valid guess
    attempts += 1

    # Calculate the difference between secret number and guess
    difference = abs(SECRET_NUMBER - data.guess)

    # Correct guess
    if data.guess == SECRET_NUMBER:

        game_status = "won"

        return GuessResponse(
            message="Congratulations! You guessed the correct number!",
            remaining_attempts=MAX_ATTEMPTS - attempts,
            status="won",
            badge="Winner",
            hint="Perfect guess!"
        )

    # Check whether the player has exhausted all attempts
    if attempts >= MAX_ATTEMPTS:

        game_status = "lost"

        return GuessResponse(
            message=f"Game over! The correct number was {SECRET_NUMBER}.",
            remaining_attempts=0,
            status="lost",
            hint="No attempts remaining."
        )

    # Determine whether the guess is too high or too low
    if data.guess < SECRET_NUMBER:

        direction_message = "Too low! Try a higher number."

    else:

        direction_message = "Too high! Try a lower number."

    # Generate proximity hint
    proximity_message = get_proximity_hint(difference)

    # Return the complete response
    return GuessResponse(
        message=direction_message,
        remaining_attempts=MAX_ATTEMPTS - attempts,
        status="playing",
        hint=proximity_message
    )


# Get game result
@router.get("/result")
def get_game_result():

    return {
        "status": game_status,
        "attempts_used": attempts,
        "remaining_attempts": MAX_ATTEMPTS - attempts
    }


from pydantic import BaseModel, Field


class GuessRequest(BaseModel):
    guess: int = Field(
        ge=1,
        le=100,
        description="Enter a number between 1 and 100"
    )


class GuessResponse(BaseModel):
    message: str
    remaining_attempts: int
    status: str
    badge: str | None = None
    hint: str | None = None

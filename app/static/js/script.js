
const guessForm = document.getElementById("guess-form");

const guessInput = document.getElementById("guess-input");
const guessButton = document.getElementById("guess-button");

const gameMessage = document.getElementById("game-message");
const gameHint = document.getElementById("game-hint");
const remaining = document.getElementById("remaining");


// Load current game information
async function loadGame() {

    try {

        const response = await fetch("/api/game/today");

        const data = await response.json();

        remaining.textContent = data.remaining_attempts;

        if (data.game_status !== "playing") {
            guessButton.disabled = true;
            guessInput.disabled = true;

            gameMessage.textContent =
                "This game has already finished. Restart the server for a fresh test.";
        }

    } catch (error) {

        gameMessage.textContent = "Unable to load the game.";

        console.error(error);
    }
}


// Submit a guess
guessForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const guess = Number(guessInput.value);

    if (!Number.isInteger(guess) || guess < 1 || guess > 100) {
        gameMessage.textContent =
            "Please enter a whole number between 1 and 100.";
        return;
    }

    guessButton.disabled = true;

    try {

        const response = await fetch("/api/game/guess", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                guess: guess
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        gameMessage.textContent = data.message;

        gameHint.textContent = data.hint || "";

        remaining.textContent = data.remaining_attempts;

        if (data.status === "won" || data.status === "lost") {

            guessButton.disabled = true;
            guessInput.disabled = true;

        } else {

            guessInput.value = "";
            guessInput.focus();
            guessButton.disabled = false;

        }

    } catch (error) {

        gameMessage.textContent = error.message;

        guessButton.disabled = false;

    }

});


// Start the page
loadGame();

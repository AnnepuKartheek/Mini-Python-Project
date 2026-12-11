"""Command-line number guessing game with testable game logic."""
from __future__ import annotations

import random
from typing import Optional


def classify_guess(guess: int, target: int) -> str:
    """Return 'low', 'high' or 'correct' for a valid guess."""
    if not 1 <= guess <= 100:
        raise ValueError("Guess must be between 1 and 100.")
    if not 1 <= target <= 100:
        raise ValueError("Target must be between 1 and 100.")
    if guess < target:
        return "low"
    if guess > target:
        return "high"
    return "correct"


def parse_guess(value: str) -> Optional[int]:
    """Parse a whole-number guess; return None for invalid/out-of-range input."""
    try:
        guess = int(value.strip())
    except (AttributeError, ValueError):
        return None
    return guess if 1 <= guess <= 100 else None


def play_game(input_fn=input, output_fn=print) -> None:
    """Run one round. Input/output functions are injectable for testing."""
    target = random.randint(1, 100)
    attempts = 0
    output_fn("\nI have selected a number between 1 and 100.")

    while True:
        choice = input_fn("Enter your guess (or 'q' to quit): ").strip()
        if choice.lower() in {"q", "quit"}:
            output_fn(f"Game ended. The number was {target}.")
            return

        guess = parse_guess(choice)
        if guess is None:
            output_fn("Please enter a whole number between 1 and 100, or 'q' to quit.")
            continue

        attempts += 1
        result = classify_guess(guess, target)
        if result == "correct":
            unit = "attempt" if attempts == 1 else "attempts"
            output_fn(f"Correct! You guessed the number in {attempts} {unit}.")
            return
        if result == "low":
            output_fn("Too low. Try a higher number.")
        else:
            output_fn("Too high. Try a lower number.")


def main() -> None:
    print("=== Number Guessing Game ===")
    while True:
        play_game()
        again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()

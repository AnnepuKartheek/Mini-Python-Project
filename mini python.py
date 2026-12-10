import random


def play_game():
    """Run one round of the number guessing game."""
    target = random.randint(1, 100)
    attempts = 0

    print("\nI have selected a number between 1 and 100.")

    while True:
        choice = input("Enter your guess (or 'q' to quit): ").strip()

        if choice.lower() in {"q", "quit"}:
            print(f"Game ended. The number was {target}.")
            return

        try:
            guess = int(choice)
        except ValueError:
            print("Please enter a valid whole number, or 'q' to quit.")
            continue

        if not 1 <= guess <= 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess == target:
            print(f"Correct! You guessed the number in {attempts} attempts.")
            return
        if guess < target:
            print("Too low. Try a higher number.")
        else:
            print("Too high. Try a lower number.")


def main():
    print("=== Number Guessing Game ===")

    while True:
        play_game()
        again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()

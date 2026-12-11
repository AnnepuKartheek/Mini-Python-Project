[![Python unit tests](https://github.com/AnnepuKartheek/Mini-Python-Project/actions/workflows/python-tests.yml/badge.svg)](https://github.com/AnnepuKartheek/Mini-Python-Project/actions/workflows/python-tests.yml)

# Number Guessing Game | Python

A small command-line project demonstrating core Python programming, input validation and automated testing through an interactive guessing game.

## Project Overview

The program selects a random whole number from 1 to 100. The player enters guesses and receives a higher/lower hint until the correct number is found or the player quits. Valid attempts are counted, and the player can start another round.

## Features

- Random target number for each round.
- Higher/lower hints and an attempt counter.
- Input validation for non-numeric and out-of-range entries.
- Quit command using `q` or `quit`.
- Replay option.
- Separate, testable game logic.
- Automated unit and game-flow tests using Python's built-in `unittest` framework.

## Project Structure

| File | Purpose |
|---|---|
| `game.py` | Game logic, input parsing and command-line flow |
| `mini python.py` | Backward-compatible entry point |
| `tests/test_game.py` | Unit and game-flow tests for guess classification, input validation, hints, attempt counting and quitting |

## Requirements

- Python 3.8 or later.
- No third-party packages required.

## Run the Game

From the repository directory:

```bash
python game.py
```

The original command remains supported:

```bash
python "mini python.py"
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Python Concepts Demonstrated

- Functions and modular programming.
- Loops and conditional logic.
- User input parsing and validation.
- Exception handling.
- Random number generation.
- Unit testing and separation of logic from the command-line interface.

---
*Portfolio focus: Python fundamentals, reliable input handling, modular code and testing.*

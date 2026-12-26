# Number Guessing Game

A command-line game written in Python. The computer picks a random number between 1 and 100, and you try to guess it within a limited number of chances.

I coded this project myself while learning Python.

## Features

- Three difficulty levels: easy, medium and hard
- "High" and "Low" hints after each wrong guess
- Shows the remaining chances before every guess
- Input validation for name, level and guess
- Reveals the secret number if you lose
- Play again without re-entering your name

## Difficulty Levels

| Level  | Chances |
|--------|---------|
| Easy   | 10      |
| Medium | 7       |
| Hard   | 5       |

## Requirements

- Python 3
- No external libraries

## How to Run

1. Clone the repository using GitHub Desktop, or download it as a ZIP and extract it.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python guessing_game.py
   ```

## How to Play

1. Enter your name.
2. Choose a level.
3. Enter a number from 1 to 100.
4. Use the "High" or "Low" hint to improve your next guess.
5. Guess correctly before your chances run out.

## Sample Output

```text
Enter your name:Asha
['easy', 'medium', 'hard']
Enter you choice:easy
Asha Enter a number between 1-100. you have 10 chance:50
High
Asha Enter a number between 1-100. you have 9 chance:25
Low
Asha Enter a number between 1-100. you have 8 chance:37
correct guess Asha
Asha Do you want to play again(y/n):n
Thankyou Asha for playing
```

## Concepts Used

- Functions and return values
- `while` loops, `break` and `while ... else`
- Conditional statements
- Exception handling with `try` / `except`
- String methods: `strip()`, `lower()`, `replace()`, `isalpha()`
- The `random` module

## Future Improvements

- Save each player's best score
- Show a leaderboard
- Build a graphical interface

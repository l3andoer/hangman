# Hangman Terminal Game

A fun, interactive Hangman game you play right in your terminal. Test your guessing skills with randomly chosen words and a colored, user-friendly interface!

---

## Features

- **Random word selection** from a large list.
- **Colored output** using the Colorama library.
- **Input validation** (no duplicates, no invalid entries).
- **Replay or exit** after every game.
- **Graceful quitting** with Ctrl+C or EOF.
- Cleans up the terminal for each round for a seamless experience.

---

## Installation

1. **Python 3** is required.
2. Install the necessary package:
    ```
    pip install colorama
    ```
3. Ensure these files are in the same directory:
    - `hangman.py` &nbsp;*(main game script)*
    - `word.py` &nbsp;*(contains `words` list and `hangman` art)*

---

## Usage

Run the game in your terminal:

python hangman.py

- When prompted, guess letters one at a time.
- Only single, alphabetical letters are accepted.
- Incorrect guesses draw parts of the hangman.
- Win by guessing the word before the hangman is fully drawn.
- After each game, type `y` to play again or `n` to quit (or use Ctrl+C at any time).


---
.
├── hangman.py # main game logic
├── word.py # provides word list + hangman figure (stages)
├── README.md # this file

## Troubleshooting

If you see this message when starting:

Can't find word.py, make sure file is installed!  

Make sure `word.py` is in the same directory as `hangman.py` and contains both the `words` variable (a list of possible words) and `hangman` (a list or dict containing the ASCII hangman stages).

**Enjoy playing Hangman in your terminal!**

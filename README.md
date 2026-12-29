# Bulls and Cows

A command-line Python implementation of the number-deduction game Bulls and Cows.

The game generates a secret four-digit number with unique digits. Guess the number using feedback after each valid attempt.

## Rules

- The secret contains exactly four unique digits.
- The first digit cannot be zero.
- Guesses must also contain exactly four unique digits and cannot start with zero.
- A **Bull** is a digit in the correct position.
- A **Cow** is a digit in the secret number but in a different position.

The game ends when the secret number is guessed correctly.

## Requirements

- Python 3

## Run

```bash
git clone https://github.com/Thota-Yatin-123/bulls-and-cows.git
cd bulls-and-cows
python3 BullsAndCows.py
```

## Concepts Practised

- Breaking game logic into functions
- Random selection of unique digits with `random.sample()`
- Sets for checking duplicate digits
- String indexing and comparison
- Loops, conditionals, and input validation
- Counting attempts and displaying feedback

## Current Limitations

- Input is validated for length, numeric characters, leading zero, and repeated digits.
- The program expects interactive text input; there is no graphical interface or difficulty setting.
- The game runs in the terminal and does not save scores between sessions.

## Author

**Yatin Thota**

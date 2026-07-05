# Random Password Generator

A simple command-line password generator built in Python. It creates a randomized password based on the number of letters, symbols, and numbers the user chooses.

## Features

- Choose how many letters, symbols, and numbers to include
- Characters are shuffled into a random order
- Generates a single password per run

## How It Works

1. The program asks the user for:
   - Number of letters
   - Number of symbols
   - Number of numbers
2. It randomly selects that many characters from predefined pools:
   - Letters: a-z and A-Z
   - Numbers: 0-9
   - Symbols: `! @ # $ % ^ & * ( ) _ + - = [ ] { } | ; : , < . >  ?`
3. All selected characters are combined into one list and shuffled randomly.
4. The shuffled characters are joined together into the final password and printed.

## File Structure

```
03_task/
├── random_password_generator.py
└── README_random_password_generator.md
```

## Requirements

- Python 3

## How to Run

```
python random_password_generator.py
```

## Notes

- The total password length equals the sum of letters, symbols, and numbers entered.
- Entering 0 for a category means no characters from that category will appear.
- Character selection is random and may include repeated characters.

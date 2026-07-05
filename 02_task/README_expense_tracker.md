# Expense Tracker

A simple command-line expense tracker built in Python. Expenses are stored in a text file (`expenses.txt`) so they persist between runs.

## Features

- Add a new expense
- View all expenses
- Calculate total spending
- Remove an expense
- Exit the program

## How It Works

The program displays a menu with 5 options and keeps running in a loop until the user chooses to exit.

1. **Add Expense** – Prompts for an expense name and amount. The amount is validated as a number (invalid input shows an error and returns to the menu). The entry is appended to `expenses.txt` in the format `name: amount`.
2. **View Expenses** – Reads `expenses.txt` and prints every recorded expense. If the file doesn't exist or is empty, it prints "No expenses recorded yet."
3. **Calculate Total Spending** – Reads all expenses from `expenses.txt`, sums the amounts, and prints the total formatted as `Rs.X.XX`.
4. **Remove Expense** – Prompts for an expense name and removes the matching entry from `expenses.txt`.
5. **Exit** – Ends the program.

If an invalid menu choice is entered, the program prints an error message and shows the menu again.

## File Structure

```
02_task/
├── expense_tracker.py
├── expenses.txt          (created automatically when an expense is added)
└── README_expense_tracker.md
```

## Requirements

- Python 3

## How to Run

```
python expense_tracker.py
```

## Notes

- Expense amounts are stored and calculated as floats.
- Expense matching for "Remove Expense" is based on an exact match of the expense name (the part before `": "`).
- Currency is displayed in Rupees (Rs.).

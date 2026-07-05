# TODO List Manager

A simple command-line TODO list manager built in Python. Tasks are stored in a text file (`tasks.txt`) so they persist between runs.

## Features

- Add a new task
- View all tasks
- Mark a task as completed
- Remove a task
- Exit the program

## How It Works

The program displays a menu with 5 options and keeps running in a loop until the user chooses to exit.

1. **Add Task** – Prompts for a task name and appends it to `tasks.txt`.
2. **View Tasks** – Reads `tasks.txt` and prints every task currently stored.
3. **Mark Task as Completed** – Prompts for a task name, finds the matching line in `tasks.txt`, and rewrites it with `" - Completed"` appended.
4. **Remove Task** – Prompts for a task name and removes the matching line from `tasks.txt`.
5. **Exit** – Ends the program.

If an invalid choice is entered, the program prints an error message and shows the menu again.

## File Structure

```
01_task/
├── TO-DO.py
├── tasks.txt          (created automatically when a task is added)
└── README_todo_list.md
```

## Requirements

- Python 3

## How to Run

```
python TO-DO.py
```

## Notes

- Task matching for "Mark as Completed" and "Remove Task" is based on an exact match of the task name (after stripping whitespace).
- `tasks.txt` must exist before using "View Tasks" (it is created automatically the first time a task is added).

# Monthly Expense Tracker

A beginner-friendly Python desktop application for recording and managing monthly expenses.

## Features

- Add expenses with a name, amount, and category.
- View expenses in a transaction table.
- Delete selected expenses.
- Clear all recorded expenses.
- View this month's spending and what is left of the monthly budget. Expenses from earlier months stay in the table but do not count against the budget.
- Set and update a monthly budget, which is remembered the next time you open the application.
- Save expenses in a JSON file so they remain available after restarting the application.
- Simple graphical user interface built with Tkinter.

## Technologies Used

- Python
- Tkinter
- JSON
- Git and GitHub

## Requirements

- Python 3 installed on your computer.
- Tkinter support in your Python installation.

## How to Run

1. Download or clone this repository.

2. Open a terminal in the "monthly-expense-tracker" folder.

3. Run:

   ```bash
   python expense_tracker.py
   ```

4. The application window will open.

## Data Storage

Expenses are stored locally in "expenses.json". The application creates or updates this file when expenses are saved.

The monthly budget is stored in "budget.json", which is created the first time you change the budget.

If "expenses.json" cannot be read, the application starts with an empty list and keeps a copy of the unreadable file as "expenses.json.bak".

## Future Improvements

- Monthly expense reports.
- Expense search and filtering.
- Charts showing spending by category.
- Export expenses to CSV.
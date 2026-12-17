# Expense-tracker
A personal expense tracker to log, categorize, and analyze daily spending.

# Expense Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Type](https://img.shields.io/badge/Type-CLI%20App-lightgrey)

A command-line application for recording and analysing personal expenses. Data is stored locally in a JSON file, so it persists between sessions. Built with Python's standard library only, so there is nothing extra to install.

## Features

- **Add expenses** with amount, category, note and date (defaults to today)
- **View all expenses** in a formatted table with a running total
- **Category summary** showing spending per category, sorted highest first, with percentages
- **Monthly view** to filter expenses by month (`YYYY-MM`)
- **Delete expenses** by their number in the list
- **Total spending** at a glance
- **Budget check** that warns you when your spending exceeds a budget you set
- **Persistent storage** in `expenses.json`
- **Input validation** for amounts, dates, budgets and menu choices
- **Error handling** for missing or corrupted data files

## Tech Stack

- Python 3.8+
- Standard library only: `json`, `datetime`

## Getting Started

### Prerequisites

Python 3.8 or higher. Check your version with:

```bash
python --version
```

### Installation and Run

```bash
git clone https://github.com/YOUR-USERNAME/expense-tracker.git
cd expense-tracker
python expense_tracker.py
```

On macOS or Linux, use `python3` instead of `python` if needed.

## Usage

When the program starts, you will see this menu:

```
===== EXPENSE TRACKER =====
1. Add expense
2. View all expenses
3. Summary by category
4. View expenses for a month
5. Delete an expense
6. Show total expenses
7. Set budget
8. Exit
```

Enter the number of the option you want. Example of adding an expense:

```
Amount: 250
Category (e.g. Food, Travel, Bills): food
Note (optional): Lunch with friends
Date (YYYY-MM-DD, press Enter for today):
Expense added and saved!
```

## Data Format

Expenses are stored in `expenses.json` as a list of records:

```json
[
    {
        "amount": 250.0,
        "category": "Food",
        "note": "Lunch with friends",
        "date": "2026-12-16"
    }
]
```

The file is created automatically the first time you add an expense.

## Project Structure

```
expense-tracker/
├── expense_tracker.py   # Main application
├── expenses.json        # Saved data (created on first run, git-ignored)
├── .gitignore
└── README.md
```

## Roadmap

- [x] Basic budget check with overspend warning
- [ ] Save the budget between sessions
- [ ] Compare the budget against the current month only
- [ ] Edit an existing expense
- [ ] Export to CSV
- [ ] Spending charts with `matplotlib`
- [ ] Refactor into an `Expense` class
- [ ] Unit tests

## What I Learned

- Structuring a program into small, single-purpose functions
- Reading and writing JSON files for persistent storage
- Validating user input and handling exceptions with `try/except`
- Working with dates using `datetime`
- Grouping and summarising data with dictionaries
- Extending an existing program with new features on my own

## Author

**Your Name**
GitHub: [@YOUR-USERNAME](https://github.com/YOUR-USERNAME)

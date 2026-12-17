"""
Expense Tracker - a command-line mini project.

Features:
- Add, view, and delete expenses
- Data is saved in expenses.json (survives after closing)
- Total spending, per-category summary, monthly filter
- Input validation and error handling
"""

import json
from datetime import datetime

FILE_NAME = "expenses.json"


# ---------- Storage ----------

def load_expenses():
    """Read expenses from the JSON file. Return empty list if no file yet."""
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: data file is corrupted. Starting with an empty list.")
        return []


def save_expenses(expenses):
    """Write the full list of expenses to the JSON file."""
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)


# ---------- Input helpers ----------

def get_amount():
    """Keep asking until the user enters a valid positive number."""
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Invalid number. Try again.")


def get_date():
    """Ask for a date in YYYY-MM-DD format. Press Enter for today."""
    while True:
        text = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
        if text == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Invalid date format. Example: 2026-12-16")


# ---------- Features ----------

def add_expense(expenses):
    amount = get_amount()
    category = input("Category (e.g. Food, Travel, Bills): ").strip().title()
    if category == "":
        category = "General"
    note = input("Note (optional): ").strip()
    date = get_date()

    expenses.append({
        "amount": amount,
        "category": category,
        "note": note,
        "date": date,
    })
    save_expenses(expenses)
    print("Expense added and saved!")


def show_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"\n{'No.':<5}{'Date':<13}{'Category':<14}{'Amount':<12}Note")
    print("-" * 60)
    for i, exp in enumerate(expenses, start=1):
        print(f"{i:<5}{exp['date']:<13}{exp['category']:<14}"
              f"{exp['amount']:<12.2f}{exp['note']}")
    print("-" * 60)
    print(f"Total: {calculate_total(expenses):.2f}")


def calculate_total(expenses):
    total = 0
    for exp in expenses:
        total += exp["amount"]
    return total


def show_category_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for exp in expenses:
        cat = exp["category"]
        totals[cat] = totals.get(cat, 0) + exp["amount"]

    grand_total = calculate_total(expenses)
    print("\nSpending by category:")
    print("-" * 40)
    # sort from highest spending to lowest
    for cat, amt in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        percent = (amt / grand_total) * 100
        print(f"{cat:<15}{amt:<12.2f}{percent:.1f}%")
    print("-" * 40)
    print(f"Total: {grand_total:.2f}")


def show_monthly_expenses(expenses):
    month = input("Enter month (YYYY-MM), e.g. 2026-12: ").strip()
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format.")
        return

    filtered = [exp for exp in expenses if exp["date"].startswith(month)]
    if not filtered:
        print(f"No expenses found for {month}.")
        return

    print(f"\nExpenses for {month}:")
    show_expenses(filtered)


def delete_expense(expenses):
    if not expenses:
        print("Nothing to delete.")
        return

    show_expenses(expenses)
    try:
        number = int(input("Enter the number of the expense to delete: "))
        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses(expenses)
            print(f"Deleted: {removed['category']} - {removed['amount']:.2f}")
        else:
            print("No expense with that number.")
    except ValueError:
        print("Please enter a valid number.")

def set_budget(expenses):
    while True:
        try:
            budget = float(input("Enter your monthly budget:"))
        except ValueError:
            print("Invalid number: try again")
            continue

        if budget <= 0:
            print("Budget must be greater than zero")
            continue

        if calculate_total(expenses) > budget:
            print("Warning: your spending exceeds the budget.")

        break




# ---------- Main menu ----------

def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Summary by category")
    print("4. View expenses for a month")
    print("5. Delete an expense")
    print("6. Show total expenses")
    print("7. Set budget")
    print("8. Exit")


def main():
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_category_summary(expenses)
        elif choice == "4":
            show_monthly_expenses(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print(f"Total expenses: {calculate_total(expenses):.2f}")
        elif choice == "7":
            set_budget(expenses)
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()

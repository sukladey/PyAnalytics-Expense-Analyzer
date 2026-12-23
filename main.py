
import csv
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "expenses.csv"


def load_expenses(path):
    """Load expense records from a CSV file."""
    expenses = []

    try:
        with open(path, mode="r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required_columns = {"date", "category", "description", "amount"}

            if not required_columns.issubset(reader.fieldnames or []):
                raise ValueError("CSV file is missing required columns.")

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    except FileNotFoundError:
        print(f"Error: File not found: {path}")
    except ValueError as error:
        print(f"Error reading expense data: {error}")

    return expenses


def total_spent(expenses):
    """Calculate the total amount spent."""
    return sum(expense["amount"] for expense in expenses)


def totals_by_category(expenses):
    """Calculate total expenses for each category."""
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


def biggest_expense(expenses):
    """Return the expense with the highest amount."""
    if not expenses:
        return None

    return max(expenses, key=lambda expense: expense["amount"])


def show_all_expenses(expenses):
    """Display all expense records."""
    print("\n" + "=" * 75)
    print("ALL EXPENSE RECORDS")
    print("=" * 75)

    print(f"{'Date':<14} {'Category':<16} {'Description':<25} {'Amount':>10}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<14} "
            f"{expense['category']:<16} "
            f"{expense['description']:<25} "
            f"{expense['amount']:>10.2f}"
        )

    print("-" * 75)
    print(f"{'Total':>64} {total_spent(expenses):>10.2f}")


def show_category_totals(expenses):
    """Display category-wise expense totals."""
    print("\nCATEGORY-WISE EXPENSE SUMMARY")
    print("-" * 35)

    for category, amount in sorted(totals_by_category(expenses).items()):
        print(f"{category:<20} {amount:>10.2f}")

    print("-" * 35)
    print(f"{'Overall Total':<20} {total_spent(expenses):>10.2f}")


def show_biggest_expense(expenses):
    """Display the largest individual expense."""
    expense = biggest_expense(expenses)

    if expense is None:
        print("\nNo expense records available.")
        return

    print("\nBIGGEST EXPENSE")
    print("-" * 40)
    print(f"Date        : {expense['date']}")
    print(f"Category    : {expense['category']}")
    print(f"Description : {expense['description']}")
    print(f"Amount      : {expense['amount']:.2f}")


def main():
    """Run the interactive expense analyzer."""
    expenses = load_expenses(DATA_FILE)

    if not expenses:
        print("No expense data available. Exiting.")
        return

    while True:
        print("\n" + "=" * 40)
        print("       PYANALYTICS EXPENSE ANALYZER")
        print("=" * 40)
        print("1. Show all expenses")
        print("2. Totals by category")
        print("3. Biggest expense")
        print("4. Quit")
        print("=" * 40)

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            show_all_expenses(expenses)

        elif choice == "2":
            show_category_totals(expenses)

        elif choice == "3":
            show_biggest_expense(expenses)

        elif choice == "4":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()

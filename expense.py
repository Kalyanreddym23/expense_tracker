
from storage import load_expenses, save_expenses


def add_expense():
    title = input("Enter title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    expenses = load_expenses()

    expense = {
        "title": title,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


def list_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\n========== All Expenses ==========")

    total = 0

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i}. Title: {expense['title']} | "
            f"Amount: ₹{expense['amount']:.2f} | "
            f"Category: {expense['category']}"
        )
        total += expense["amount"]

    print("----------------------------------")
    print(f"Total Expenses: ₹{total:.2f}")


def filter_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    category = input("Enter category to filter: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    filtered = [
        expense for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    if not filtered:
        print(f"No expenses found in category '{category}'.")
        return

    print(f"\nExpenses in category: {category}")

    for i, expense in enumerate(filtered, start=1):
        print(
            f"{i}. {expense['title']} | "
            f"₹{expense['amount']:.2f} | "
            f"{expense['category']}"
        )


def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\n========== Expenses ==========")

    for i, expense in enumerate(expenses, start=1):
        print(
            f"{i}. {expense['title']} | "
            f"₹{expense['amount']:.2f} | "
            f"{expense['category']}"
        )

    try:
        index = int(input("Enter expense number to delete: ")) - 1
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if index < 0 or index >= len(expenses):
        print("Invalid expense number.")
        return

    deleted = expenses.pop(index)
    save_expenses(expenses)

    print(f"Deleted expense: {deleted['title']}")

import json


def add_expense():
    print("Enter title: ")
    title = input()
    print("Enter amount: ")
    try:
        amount = float(input())
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
            return
    except ValueError:
        print("Invalid input for amount. Please enter a number.")
        return
    print("Enter category: ")
    category = input()

    expense = {
        "title": title,
        "amount": amount,
        "category": category
    }

    with open("expenses.json", "r") as f:
        expenses = json.load(f)

    expenses.append(expense)

    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)
    print("Expense added successfully!")


def list_expenses():

    with open("expenses.json", "r") as f:
        expenses = json.load(f)

    if not expenses:
        print("No expenses found, please add an expense first.")
        return
    
    print("Expenses:")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. Title: {expense['title']}, Amount: {expense['amount']}, Category: {expense['category']}")

def delete_expense():
    with open("expenses.json", "r") as f:
        expenses = json.load(f)

    if not expenses:
        print("No expenses found, please add an expense first.")
        return

    print("Expenses:")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. Title: {expense['title']}, Amount: {expense['amount']}, Category: {expense['category']}")

    print("Enter the number of the expense you want to delete: ")
    index = int(input()) - 1

    if index < 0 or index >= len(expenses):
        print("Invalid index. Please try again.")
        return

    deleted_expense = expenses.pop(index)

    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)
    
    print(f"Deleted expense: Title: {deleted_expense['title']}, Amount: {deleted_expense['amount']}, Category: {deleted_expense['category']}")


def filter_expenses():
    with open("expenses.json", "r") as f:
        expenses = json.load(f)

    if not expenses:
        print("No expenses found, please add an expense first.")
        return

    print("Enter the category to filter by: ")
    category = input()

    filtered_expenses = [expense for expense in expenses if expense['category'].lower() == category.lower()]

    if not filtered_expenses:
        print(f"No expenses found for category '{category}'.")
        return

    print(f"Expenses in category '{category}':")
    for i, expense in enumerate(filtered_expenses, start=1):
        print(f"{i}. Title: {expense['title']}, Amount: {expense['amount']}, Category: {expense['category']}")  
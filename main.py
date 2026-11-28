
from expense import add_expense, list_expenses, delete_expense, filter_expenses

print("========= Expense Tracker =========")

while True:
    menu = [
        "\n1. Add Expense",
        "\n2. List Expenses",
        "\n3. Filter Expenses",
        "\n4. Delete Expense",
        "\n5. Exit"
    ]

    print(*menu, sep="")
    try:
        option = int(input("\nEnter your option: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if option == 1:
        add_expense()

    elif option == 2:
        list_expenses()

    elif option == 3:
        filter_expenses()

    elif option == 4:
        delete_expense()

    elif option == 5:
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid option. Please try again.")

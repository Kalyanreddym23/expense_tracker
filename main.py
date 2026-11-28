
from expense import (
    add_expense,
    list_expenses,
    filter_expenses,
    delete_expense
)


def main():
    print("========= Expense Tracker =========")

    while True:
        print("\n1. Add Expense")
        print("2. List Expenses")
        print("3. Filter Expenses")
        print("4. Delete Expense")
        print("5. Exit")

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


if __name__ == "__main__":
    main()
4

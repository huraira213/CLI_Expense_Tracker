from logics.expense_manager import add_expense, view_all_expenses, delete_expense, update_expense


def main():
    while True:
        print("\n------Welcome-----")
        print("1. Add new expense")
        print("2. View all expenses")
        print("3. Delete an expense")
        print("4. Update an expense")
        print("5. Exit")
        chioce = input("Enter your choice: ").strip()
        if chioce == "1":
            add_expense()
        elif chioce == "2":
            view_all_expenses()
        elif chioce == "3":
            delete_expense()
        elif chioce == "4":
            update_expense()
        elif chioce == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()

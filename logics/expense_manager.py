from data.file_manager import load_expenses, save_expenses, get_next_id


def add_expense():
    """Handle the complete process of adding a new expense"""
    expenses = load_expenses()

    print(" -- Add new expense --")
    name = input("Enter the name of the expense: ").strip()

    # Input validation for amount
    while True:
        amount_input = input("Enter the amount of the expense: ").strip()
        try:
            amount = int(amount_input)
            if amount <= 0:
                print("Invalid amount. Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a valid number.")

    # Create new expense with proper ID
    new_expense = {
        "id": get_next_id(expenses),
        "item": name,
        "amount": amount
    }

    # Add to list and save
    expenses.append(new_expense)
    save_expenses(expenses)
    print(f"Expense added successfully.")

def view_all_expenses():
    expenses = load_expenses()
    print(" -- View all expenses --")
    for expense in expenses:
        print(f"{expense['id']}.  on {expense['item']} you spend {expense['amount']}")

def get_id():
    expense_id = int(input("Enter the ID of the expense you want to delete:"))
    if expense_id <= 0:
        print("Invalid ID. Please enter a positive number.")
        return get_id()
    else:
        return expense_id

def delete_expense():
    expense_id = get_id()
    expenses = load_expenses()
    for expense in expenses:
        if expense['id'] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print(f"Expense with ID {expense_id} deleted successfully.")
            return
    print(f"No expense found with ID {expense_id}.")

def update_expense():
    expense_id = get_id()
    expenses = load_expenses()
    try:
        for expense in expenses:
            if expense['id'] == expense_id:
                name = input("Enter the new name of the expense: ").strip()
                amount = int(input("Enter the new amount of the expense: "))
                expense['item'] = name
                expense['amount'] = amount
                save_expenses(expenses)
                print(f"Expense with ID {expense_id} updated successfully.")
    except Exception as e:
        print(f"Error updating expense: {e}")
import json

def load_expenses():
    """Load all expenses from the JSON file"""
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_expenses(expenses):
    """Save all expenses to the JSON file (overwrites)"""
    try:
        with open("expenses.json", "w") as file:
            json.dump(expenses, file, indent=4)
    except Exception as e:
        print(f"Error saving expenses: {e}")


def get_next_id(expenses):
    """Generate the next ID based on existing expenses"""
    if not expenses:
        return 1
    return max(expense['id'] for expense in expenses) + 1



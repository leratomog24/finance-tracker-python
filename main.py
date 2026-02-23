import json
import os

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"income": [], "expenses": []}
    
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {"income": [], "expenses": []}

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def add_income(data):
    try:
        amount = float(input("Enter income amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.\n")
            return
    except ValueError:
        print("Invalid number entered.\n")
        return

    source = input("Enter income source: ")

    data["income"].append({
        "source": source,
        "amount": amount
    })

    save_data(data)
    print("Income added successfully!\n")

def add_expense(data):
    try:
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.\n")
            return
    except ValueError:
        print("Invalid number entered.\n")
        return

    category = input("Enter expense category: ")

    data["expenses"].append({
        "category": category,
        "amount": amount
    })

    save_data(data)
    print("Expense added successfully!\n")

def view_summary(data):
    total_income = sum(item["amount"] for item in data["income"])
    total_expenses = sum(item["amount"] for item in data["expenses"])

    print("\n--- Financial Summary ---")
    print(f"Total Income: {total_income}")
    print(f"Total Expenses: {total_expenses}")
    print(f"Balance: {total_income - total_expenses}\n")

def category_breakdown(data):
    categories = {}

    for expense in data["expenses"]:
        category = expense["category"]
        amount = expense["amount"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    print("\n--- Expense Breakdown by Category ---")
    for category, total in categories.items():
        print(f"{category}: {total}")
    print()

def main():
    data = load_data()

    while True:
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary")
        print("4. View Breakdown Expense")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_income(data)
        elif choice == "2":
            add_expense(data)
        elif choice == "3":
            view_summary(data)
        elif choice == "4":
            category_breakdown(data)
        elif choice == "5":
            break
        else:
            print("Invalid choice\n")

if __name__ == "__main__":
    main()
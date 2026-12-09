expenses = []
def add_expense():
    description = input("Enter expense description: ")
    try:
        amount = float(input("Enter expense amount: "))
        if amount > 0:
            expenses.append((description, amount))
            print("Expense added successfully!")
        else:
            print("Amount must be a positive number.")
    except ValueError:
        print("Invalid input! Please enter a valid number.")
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
    else:
        print("\n All Expenses")
        for description, amount in expenses:
            print(f"{description}: Rs. {amount:.2f}")
def calculate_total():
    total = sum(amount for description, amount in expenses)
    print(f"Total Expenses: Rs. {total:.2f}")
while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        calculate_total()
    elif choice == '4':
        print("Thank you for using Daily Expense Tracker!")
        break
    else:
        print("Invalid choice! Please select between 1 and 4.")

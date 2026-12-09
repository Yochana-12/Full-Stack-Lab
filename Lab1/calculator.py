class Calculator:
    def add(self, a, b):
        return a + b
    def subtract(self, a, b):
        return a - b
    def multiply(self, a, b):
        return a * b
    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error! Division by zero is not allowed."
calc = Calculator()
while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == '5':
        print("Thank you!")
        break
    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if choice == '1':
            result = calc.add(num1, num2)
        elif choice == '2':
            result = calc.subtract(num1, num2)
        elif choice == '3':
            result = calc.multiply(num1, num2)
        elif choice == '4':
            result = calc.divide(num1, num2)
        print("Result:", result)
    else:
        print("Invalid choice! Please try again.")

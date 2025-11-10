def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

def calculator():
    print(" Basic Calculator")
    print("Select operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

    choice = input("Enter choice (1/2/3/4): ").strip()

    if choice not in ('1', '2', '3', '4'):
        print(" Invalid choice. Please select 1, 2, 3, or 4.")
        return

    try:
        num1 = float(input("Enter first number: ").strip())
        num2 = float(input("Enter second number: ").strip())
    except ValueError:
        print(" Invalid input. Please enter numeric values.")
        return

    if choice == '1':
        print(f" Result: {num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f" Result: {num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f" Result: {num1} * {num2} = {multiply(num1, num2)}")
    elif choice == '4':
        result = divide(num1, num2)
        print(f" Result: {num1} / {num2} = {result}")

# Run the calculator
calculator()
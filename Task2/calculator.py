def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_operation():
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Enter the operation number (1-4): ")
        if choice in {"1", "2", "3", "4"}:
            return choice
        print("Invalid choice. Please enter 1, 2, 3, or 4.")


def calculate(a, b, operation):
    if operation == "1":
        return a + b
    elif operation == "2":
        return a - b
    elif operation == "3":
        return a * b
    elif operation == "4":
        if b == 0:
            return None
        return a / b


def main():
    print("Simple Calculator")
    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")
    op = get_operation()

    result = calculate(num1, num2, op)
    if result is None:
        print("Error: Division by zero is not allowed.")
    else:
        ops = {"1": "+", "2": "-", "3": "*", "4": "/"}
        print(f"{num1} {ops[op]} {num2} = {result}")


if __name__ == "__main__":
    main()

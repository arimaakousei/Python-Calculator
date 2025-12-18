# Constant
RESULT_TEXT = "Result:"

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


def calculator():
    print("---- Python Calculator ----")

    while True:
        print("\nSelect an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Exiting calculator. Goodbye!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if choice == "1":
            print(RESULT_TEXT, add(num1, num2))
        elif choice == "2":
            print(RESULT_TEXT, subtract(num1, num2))
        elif choice == "3":
            print(RESULT_TEXT, multiply(num1, num2))
        elif choice == "4":
            print(RESULT_TEXT, divide(num1, num2))


if __name__ == "__main__":
    calculator()

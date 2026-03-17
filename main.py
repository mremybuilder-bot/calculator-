def calculator():
    print("=== Simple Calculator ===")
    print("Available operations: +, -, *, /")
    print("Type 'exit' to quit.\n")

    while True:
        operation = input("Enter operation (+, -, *, /) or 'exit': ").strip()

        if operation.lower() == 'exit':
            print("Calculator closed.")
            break

        if operation not in ['+', '-', '*', '/']:
            print("Invalid operation. Please choose +, -, *, / or 'exit'.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed.\n")
                    continue
                result = num1 / num2

            print(f"Result: {result}\n")

        except ValueError:
            print("Invalid input. Please enter numeric values.\n")

if __name__ == "__main__":
    calculator()

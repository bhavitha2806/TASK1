def calculate(num1, num2, operator):
    """Perform a calculation based on the operator."""
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator in ("*", "x", "X"):
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2
    else:
        raise ValueError("Invalid operator.")


def parse_number(value):
    """Convert user input to a float."""
    try:
        return float(value)
    except ValueError:
        raise ValueError("Invalid number.")


def perform_calculation():
    """Get input from the user and display the result."""
    try:
        num1 = parse_number(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ").strip()
        num2 = parse_number(input("Enter second number: "))

        result = calculate(num1, num2, operator)
        print(f"Result: {result}")

    except ValueError as e:
        print(f"Error: {e}")
    except ZeroDivisionError as e:
        print(f"Error: {e}")


def main():
    while True:
        print("\n=== Simple Calculator ===")
        print("1. Perform Calculation")
        print("2. Clear")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            perform_calculation()

        elif choice == "2":
            print("Calculator cleared.")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid menu option. Please try again.")


if __name__ == "__main__":
    main()

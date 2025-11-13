def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    try:
        return x / y
    except ZeroDivisionError:
        return "Error: Division by zero"

def calculator():
    print("This is a command-line calculator:")
    print("You can choose any operation (+, -, *, /) or type 'exit' to quit.\n")

    while True:
        choice = input("Enter operation (+, -, *, /) or 'exit': ")

        if choice.lower() == "exit":
            print("Exiting calculator. Goodbye!")
            break

        if choice not in ["+", "-", "*", "/"]:
            print("Invalid operation. Try again.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.\n")
            continue

        if choice == "+":
            print("Result:", add(num1, num2))
        elif choice == "-":
            print("Result:", subtract(num1, num2))
        elif choice == "*":
            print("Result:", multiply(num1, num2))
        elif choice == "/":
            print("Result:", divide(num1, num2))

        print()  # Blank line for readability

if __name__ == "__main__":
    calculator()

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

print("=== Simple Calculator ===")
print("Select operation: +  -  *  /")

while True:
    op = input("\nEnter operator (+, -, *, /) or 'exit' to quit: ")

    if op.lower() == 'exit':
        print("Goodbye!")
        break

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if op == '+':
            print("Result:", add(num1, num2))
        elif op == '-':
            print("Result:", subtract(num1, num2))
        elif op == '*':
            print("Result:", multiply(num1, num2))
        elif op == '/':
            print("Result:", divide(num1, num2))
        else:
            print("Invalid operator! Please use +, -, *, or /.")
    except ValueError:
        print("Invalid input! Please enter numbers only.")

# Basic Calculator Program

# Ask the user for two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Ask the user for the operation
operation = input("Enter operation (plus, minus, multiply, divide): ").lower()

# Perform the operation
if operation == "plus":
    result = num1 + num2
    print(f"{num1} plus {num2} equals {result}")
elif operation == "minus":
    result = num1 - num2
    print(f"{num1} minus {num2} equals {result}")
elif operation == "multiply":
    result = num1 * num2
    print(f"{num1} multiply {num2} equals {result}")
elif operation == "divide":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} divide {num2} equals {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation. Please enter plus, minus, multiply, or divide.")
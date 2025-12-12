
# Take input for the first number and convert it to a float
num1 = float(input("Enter the first number: "))

# Take input for the second number and convert it to a float
num2 = float(input("Enter the second number: "))

# Take input for the operation
# Available operations are +, -, *, /
operator = input("Enter an operation (+, -, *, /): ")

# Perform the calculation using if-elif-else statements
if operator == '+':
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")
elif operator == '-':
    result = num1 - num2
    print(f"Result: {num1} - {num2} = {result}")
elif operator == '*':
    result = num1 * num2
    print(f"Result: {num1} * {num2} = {result}")
elif operator == '/':
    # Check for division by zero
    if num2 != 0:
        result = num1 / num2
        print(f"Result: {num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
        result = None # Set result to None or handle as an error
else:
    print("Error: Invalid operator entered. Please use +, -, *, or /.")
    result = None # Set result to None or handle as an error
print("Simple Calculator:")
x = int(input("Enter the x number: "))
y = int(input("Enter the y number: "))
operation = input("Enter the operation: {+, -, *, /, %} ")

if operation == "+":
    result = x + y
elif operation == "-":
    result = x - y
elif operation == "*":
    result = x * y
elif operation == "/":
    if y == 0:
        result = "Error! Division by zero."
    else:
        result = x / y
elif operation == "%":
    result = x % y
else:
    result = "Invalid operation."

print("Result:", result)
